import urllib.request
import json

from datetime import datetime, timedelta

# Get hourly snowfall forecast data from　８days Open-Meteo API
def get_weather_data():

    # get internet data
    url = "https://api.open-meteo.com/v1/forecast?latitude=66.5039&longitude=25.7294&hourly=snowfall&forecast_days=8&timezone=Europe%2FHelsinki"
    req = urllib.request.Request(url)
    raw_data = urllib.request.urlopen(req).read().decode("utf-8")

    data = json.loads(raw_data)

    return data


# Calculate the start and end time of a 24-hour forecast period
def get_forecast_period(today, day):

    # start_time is always 6a.m. on the day.
    start_time = datetime(today.year, today.month, today.day, 6) + timedelta(days=day)

    # end_time is 6a.m. in the following day
    end_time = start_time + timedelta(hours=24)

    return start_time, end_time



