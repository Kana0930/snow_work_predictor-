import urllib.request
import json

# Get hourly snowfall forecast data from　８days Open-Meteo API
def get_weather_data():

    # get internet data
    url = "https://api.open-meteo.com/v1/forecast?latitude=66.5039&longitude=25.7294&hourly=snowfall&forecast_days=8&timezone=Europe%2FHelsinki"
    req = urllib.request.Request(url)
    raw_data = urllib.request.urlopen(req).read().decode("utf-8")

    data = json.loads(raw_data)

    return data



