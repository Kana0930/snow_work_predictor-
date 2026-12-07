import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

from weather import (get_weather_data, get_forecast_period,
                     calculate_total_snowfall_for_each_period, get_snowwork_prediction)

# Set the page configuration
st.set_page_config(
    page_title="Daily Snow Forecast",
    page_icon="❄️",
    layout="wide",
)

# Display the page title
st.title("❄️Daily Snow Forecast")

# Display the location
st.write("Snowfall forecast for Rovaniemi, Finland")

# Get weather data from Open-Meteo
data = get_weather_data()

# Exact hourly forecast data
times = data["hourly"]["time"]
snowfall = data["hourly"]["snowfall"]

# Get today's date in Finland
finland_timezone = ZoneInfo("Europe/Helsinki")
today = datetime.now(finland_timezone).replace(tzinfo=None)

# Prepare forecast data
dates = []
snow_amounts = []
predictions = []

# Calculate snowfall for 7 days
for day in range(7):

    # Get forecast period
    start_time, end_time = get_forecast_period(today, day)

    # Calculate total snowfall
    total_snow = calculate_total_snowfall_for_each_period(times, snowfall, start_time, end_time)

    # Predict snow work levels
    snowwork_prediction = get_snowwork_prediction(total_snow)

    dates.append(end_time.strftime("%A, %d %B"))
    snow_amounts.append(total_snow)
    predictions.append(snowwork_prediction)