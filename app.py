import pandas as pd
import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 30.19,
    "longitude": 71.47,
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
    "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
    "timezone": "Asia/Karachi",
}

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
print(df.head())