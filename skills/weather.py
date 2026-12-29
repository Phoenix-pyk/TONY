import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.json"
API_URL = "https://api.open-meteo.com/v1/forecast"


def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

def fetch_forecast(location):
    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "hourly": "temperature_2m,apparent_temperature,precipitation_probability,cloud_cover,wind_gusts_10m,is_day",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "timezone": "auto",
        "forecast_hours": 12,
    }
    with urlopen(f"{API_URL}?{urlencode(params)}", timeout=10) as response:
        return json.load(response)


config = load_config()
forecast = fetch_forecast(config["location"])
print(len(forecast["hourly"]["time"]))