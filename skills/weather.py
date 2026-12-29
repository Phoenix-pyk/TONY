import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.json"
API_URL = "https://api.open-meteo.com/v1/forecast"


def load_config():
    """Read TONY's settings from config.json."""
    with open(CONFIG_PATH) as f:
        return json.load(f)

def fetch_forecast(location):
    """Fetch weather forecast from Open-Meteo API."""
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

def line_up_hours(forecast):
    """Turn Open-Meteo's separate lists into one dictionary per hour."""
    hourly = forecast["hourly"]
    hours = []
    for i in range(len(hourly["time"])):
        # Item i in every list belongs to the same hour
        hours.append({name: values[i] for name, values in hourly.items()})
    return hours

def find_highlights(hours):
    """Pick out the hours that matter most for going outside"""
    return{
        "coldest": min(hours, key=lambda hour: hour["temperature_2m"]),
        "hottest": max(hours, key=lambda hour: hour["temperature_2m"]),
        "rainiest": max(hours, key=lambda hour: hour["precipitation_probability"]),
        "gustiest": max(hours, key=lambda hour: hour["wind_gusts_10m"]),
        "clouds": sum(hour["cloud_cover"] for hour in hours) / len(hours),
    }

config = load_config()
forecast = fetch_forecast(config["location"])
hours = line_up_hours(forecast)
highlights = find_highlights(hours)
print(highlights["coldest"])