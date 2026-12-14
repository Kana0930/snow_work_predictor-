import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo
import matplotlib.pyplot as plt
import pandas as pd
from weather import (get_weather_data, get_forecast_period, calculate_total_snowfall_for_each_period)


# Page title
st.title("❄️ Snowfall Chart")

st.write("7-day snowfall forecast for Rovaniemi, Finland")

# Get weather data
data = get_weather_data()

times = data["hourly"]["time"]
snowfall = data["hourly"]["snowfall"]

# Get today's date in Finland
finland_timezone = ZoneInfo("Europe/Helsinki")
today = datetime.now(finland_timezone).replace(tzinfo=None)

# Prepare forecast data
dates = []
snow_amounts = []

# Calculate snowfall for 7 days
for day in range(7):

    # Get forecast period
    start_time, end_time = get_forecast_period(today, day)

    # Calculate total snowfall
    total_snow = calculate_total_snowfall_for_each_period(times, snowfall, start_time, end_time)

    # Save forecast data
    dates.append(end_time.strftime("%d %b"))
    snow_amounts.append(total_snow)

# Make the bar chart
plt.bar(dates, snow_amounts, color='blue')
plt.title("7-Day Snowfall Forecast")
plt.xlabel("Date")
plt.ylabel("Snowfall (cm)")

plt.tight_layout()

st.pyplot(plt.gcf())
plt.close()


# Create DataFrame
chart_data = {
    "Date" : dates,
    "Snowfall(cm)" : snow_amounts
}
chart = pd.DataFrame(chart_data)

# Show data table
st.subheader("Snowfall Details")
st.dataframe(chart)