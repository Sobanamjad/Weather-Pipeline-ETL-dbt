import os
from datetime import datetime
import pandas as pd
import requests
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

def fetch_weather_data():
    """Fetch weather data from Open-Meteo API"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 30.19,
        "longitude": 71.47,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "Asia/Karachi",
    }
    
    print("Fetching weather data from API...")
    response = requests.get(url, params=params, timeout=30)
    
    if response.status_code != 200:
        print(f" API Error: {response.status_code}")
        exit(1)
    
    data = response.json()
    
    if "hourly" not in data:
        print(" API response missing 'hourly' data")
        exit(1)
    
    df = pd.DataFrame(data["hourly"])
    print(f"Fetched {len(df)} weather records")
    return df

def transform_data(df):
    """Transform raw weather data"""
    print("Transforming weather data...")
    
    df["time"] = pd.to_datetime(df["time"])
    df["date"] = df["time"].dt.date
    df["hour"] = df["time"].dt.hour
    df["day_name"] = df["time"].dt.day_name()
    df["month"] = df["time"].dt.month
    df["loaded_at"] = datetime.now()
    
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/multan-weather-clean.csv", index=False)
    
    print(f" Transformed {len(df)} records")
    return df

def load_to_database(df):
    """Load transformed data to PostgreSQL"""
    DATABASE_URL = os.getenv("DATABASE_URL")
    
    if not DATABASE_URL:
        print(" DATABASE_URL not found in environment variables")
        exit(1)
    
    print("Connecting to database...")
    engine = create_engine(DATABASE_URL)
    
    df.to_sql(
        name="weather_data",
        con=engine,
        if_exists="append",
        index=False
    )
    
    print(f"Loaded {len(df)} records to database")

def run_etl():
    """Run the complete ETL pipeline"""
    print("=" * 50)
    print("Starting ETL Pipeline")
    print("=" * 50)
    
    df = fetch_weather_data()
    df = transform_data(df)
    load_to_database(df)
    
    print("=" * 50)
    print("ETL Pipeline completed successfully")
    print("=" * 50)

if __name__ == "__main__":
    run_etl()
