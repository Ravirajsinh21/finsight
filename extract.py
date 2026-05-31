import requests
import pandas as pd
from dotenv import load_dotenv
import os
from datetime import datetime
import time

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("ALPHA_VANTAGE_KEY")

# Stock symbols we want to analyze
SYMBOLS = ["JPM", "RY", "TD", "BAC"]

def fetch_stock_data(symbol):
    print(f"Fetching data for {symbol}...")
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}&outputsize=compact"
    
    response = requests.get(url)
    data = response.json()

    # Extract the daily time series
    time_series = data.get("Time Series (Daily)", {})
    
    if not time_series:
        print(f"⚠️ No data found for {symbol}. Check API key or symbol.")
        return None

    # Convert to dataframe
    df = pd.DataFrame.from_dict(time_series, orient="index")
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()

    # Rename columns
    df.columns = ["open", "high", "low", "close", "volume"]
    
    # Convert to numbers
    df = df.astype(float)
    
    # Add symbol column
    df["symbol"] = symbol

    return df

def validate_data(df, symbol):
    print(f"Validating data for {symbol}...")
    issues = []

    # Check for missing values
    if df.isnull().any().any():
        issues.append("Contains missing values")

    # Check for negative prices
    if (df[["open", "high", "low", "close"]] < 0).any().any():
        issues.append("Contains negative prices")

    # Check for zero volume
    if (df["volume"] == 0).any():
        issues.append("Contains zero volume days")

    if issues:
        print(f"⚠️ Issues found in {symbol}: {', '.join(issues)}")
    else:
        print(f"✅ {symbol} data looks clean!")

    return issues

def detect_anomalies(df, symbol):
    print(f"Detecting anomalies for {symbol}...")
    
    # Flag days where price moved more than 5% in a day
    df["daily_return"] = df["close"].pct_change() * 100
    df["anomaly"] = df["daily_return"].abs() > 5
    
    anomalies = df[df["anomaly"] == True]
    if not anomalies.empty:
        print(f"🚨 {len(anomalies)} anomalies detected in {symbol}")
    else:
        print(f"✅ No anomalies in {symbol}")
    
    return df

# Run everything
all_data = []

for symbol in SYMBOLS:
    df = fetch_stock_data(symbol)
    if df is not None:
        validate_data(df, symbol)
        df = detect_anomalies(df, symbol)
        all_data.append(df)
        print("⏳ Waiting 15 seconds before next request...")
    time.sleep(15)

# Combine all stocks into one dataframe
final_df = pd.concat(all_data)
final_df = final_df.reset_index()
final_df = final_df.rename(columns={"index": "date"})

# Save to CSV
final_df.to_csv("stock_data.csv", index=False)
print("\n✅ Data saved to stock_data.csv!")
print(f"Total rows: {len(final_df)}")