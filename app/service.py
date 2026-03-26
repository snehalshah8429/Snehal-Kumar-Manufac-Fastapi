import pandas as pd

def calculate_ma(df, window=7):
    df = df.sort_values(by="Date")  # FIXED
    df["ma"] = df["Price"].rolling(window=window).mean()
    df["ma"] = df["ma"].fillna(0)
    return df

def detect_anomaly(df, window=7, z_threshold=2.5):
    df = df.sort_values(by="Date")

    # rolling mean & std
    rolling_mean = df["Price"].rolling(window=window).mean()
    rolling_std = df["Price"].rolling(window=window).std()

    # avoid division by zero
    rolling_std = rolling_std.replace(0, 1)

    # z-score
    df["z"] = (df["Price"] - rolling_mean) / rolling_std

    # fill NaN
    df["z"] = df["z"].fillna(0)

    # anomaly flag
    df["isAnomaly"] = df["z"].abs() >= z_threshold

    return df