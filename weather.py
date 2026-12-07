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


# Calculate the total snowfall during a 24-hour forecast period
def calculate_total_snowfall_for_each_period(times, snowfall, start_time, end_time):

    data_count = len(times)
    total_snow = 0
    for i in range(data_count):

        # Convert the time string into a detetime object with strptime()
        current_time = datetime.strptime(times[i], "%Y-%m-%dT%H:%M")
        snow = snowfall[i]

        # Calculate total snow fall for each period (between start time and end time)
        if start_time <= current_time < end_time:
            total_snow = total_snow + snow[i]
            total_snow = round(total_snow, 2)

    return total_snow


# Determine the snow work possibility based on the total snow.
# if the snow fall is 5cm or more than 5cm: HIGH
# if less than 5cm but 2cm or more than 2cm then: MEDIUM
# if less than 2cm: LOW
def get_snowwork_prediction(total_snow):
    if total_snow >= 5:
        return "HIGH"
    elif total_snow >= 2:
        return "MEDIUM"
    else:
        return "LOW"
