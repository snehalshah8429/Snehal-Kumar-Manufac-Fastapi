from fastapi import FastAPI
import pandas as pd
from app.service import calculate_ma, detect_anomaly


app = FastAPI()

# load data once
df = pd.read_csv("data.csv")

# clean column names (remove spaces)
df.columns = df.columns.str.strip()

# rename to simple names
df.rename(columns={
    "Metro Cities": "City",
    "Products": "Product",
    "Calendar Day": "Date",
    "Retail Selling Price (Rsp) Of Petrol And Diesel (UOM:INR/L(IndianRupeesperLitre)), Scaling Factor:1": "Price"
}, inplace=True)

# convert date
df["Date"] = pd.to_datetime(df["Date"])

df.fillna(0, inplace=True)


@app.get("/health_check")
def home():
    return {"message": "API is working"}

@app.get("/ts/raw")
def get_raw(city: str, product: str, from_date: str = None, to_date: str = None):
    
    filtered = df[
        (df["City"] == city) &
        (df["Product"] == product)
    ]

    if from_date:
        filtered = filtered[filtered["Date"] >= pd.to_datetime(from_date)]

    if to_date:
        filtered = filtered[filtered["Date"] <= pd.to_datetime(to_date)]

    filtered = filtered.sort_values(by="Date", ascending=False)

    result = [
        {
            "date": str(row["Date"].date()),
            "price": row["Price"],
            "unit": "INR/L"
        }
        for _, row in filtered.iterrows()
    ]

    return result

@app.get("/ts/ma")
def get_ma(city: str, product: str, window: int = 7):

    filtered = df[
        (df["City"] == city) &
        (df["Product"] == product)
    ]

    filtered = calculate_ma(filtered, window)

    result = [
        {
            "date": str(row["Date"].date()),
            "price": row["Price"],
            "ma": row["ma"]
        }
        for _, row in filtered.iterrows()
    ]

    return result


@app.get("/ts/anomaly")
def get_anomaly(
    city: str,
    product: str,
    window: int,
    z: float
):
    
    filtered = df[
        (df["City"] == city) &
        (df["Product"] == product)
    ]

    # apply anomaly detection
    filtered = detect_anomaly(filtered, window, z)

    # newest first (IMPORTANT)
    filtered = filtered.sort_values(by="Date", ascending=False)

    result = [
        {
            "date": str(row["Date"].date()),
            "price": row["Price"],
            "z": round(row["z"], 2),
            "isAnomaly": bool(row["isAnomaly"])
        }
        for _, row in filtered.iterrows()
    ]

    return result