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
# ?latitude=52.52&longitude=13.41&current=temperature_2m&hourly=temperature_2m"

response = requests.get(url, params=params)

data = response.json()

df = pd.DataFrame(data)
print(df)