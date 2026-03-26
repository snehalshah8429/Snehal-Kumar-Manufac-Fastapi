# India Metro Fuel Price Time-Series API

## Overview

This project implements a FastAPI-based backend service to analyze Retail Selling Price (RSP) data of Petrol and Diesel across metro cities in India. The API provides raw data, moving averages, and anomaly detection using time-series analysis.

## Tech Stack

* FastAPI
* Pandas
* Uvicorn
* Docker

## Features

* Retrieve raw fuel price data
* Compute moving averages over a rolling window
* Detect anomalies using Z-score method
* In-memory data processing (no database)

## Project Structure

```
.
├── app/
│   ├── main.py
│   ├── service.py
│   └── utils.py
├── data.csv
├── Dockerfile
├── requirements.txt
└── README.md
```

## Setup Instructions

### Run Locally

1. Create and activate virtual environment
2. Install dependencies:
   pip install -r requirements.txt
3. Start server:
   uvicorn app.main:app --reload
4. Open:
   http://127.0.0.1:8000/docs

### Run with Docker

1. Build image:
   docker build -t fuel-api .
2. Run container:
   docker run -p 8000:8000 fuel-api
3. Open:
   http://localhost:8000/docs

## API Endpoints

### GET /ts/raw

Returns raw fuel price data filtered by city, product, and date range.

Query Parameters:

* city (Delhi, Mumbai, Chennai, Kolkata)
* product (Petrol, Diesel)
* from_date (optional, YYYY-MM-DD)
* to_date (optional, YYYY-MM-DD)

---

### GET /ts/ma

Returns moving average of fuel prices over a rolling window.

Query Parameters:

* city
* product
* window 

---

### GET /ts/anomaly

Detects anomalies using Z-score.

Query Parameters:

* city
* product
* window 
* z 

## Notes

* Missing values are treated as 0
* Data is processed in-memory using Pandas
* Results are returned in JSON format
