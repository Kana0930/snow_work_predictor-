import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd

from weather import (get_weather_data, get_forecast_period,
                     calculate_total_snowfall_for_each_period, get_snowwork_prediction)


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
# prepare empty lists for each data
dates = []
snow_amounts = []
predictions = []

for day in range(7):

    # Get a forecast period (start time and end time)
    start_time, end_time = get_forecast_period(today, day)

    # Calculate total snowfall of the period
    total_snow = calculate_total_snowfall_for_each_period(times, snowfall, start_time, end_time)

    # Get snow work probability based on the total snowfall
    snowwork_prediction = get_snowwork_prediction(total_snow)

    # Making lists then make them into a table later with pandas
    dates.append(end_time.strftime("%a, %d %b %H:%M"))
    snow_amounts.append(total_snow)
    predictions.append(snowwork_prediction)

#--------------------------------------------------------------------------------
# making the selected box
# Select a forecast date
st.header("Choose a Date")
selected_date = st.selectbox("Select a day to see the forecast",dates)

# Find selected forecast
selected_index = dates.index(selected_date)
selected_snow = snow_amounts[selected_index]
selected_prediction = predictions[selected_index]

# Show selected forecast
st.subheader(selected_date)
st.metric("Total Snowfall", f"{selected_snow} cm")

# Show snow work possibility
# Change the color deoend on the possibility
if selected_prediction == "HIGH":
    st.error("HIGH - Snow work is likely")

elif selected_prediction == "MEDIUM":
    st.warning("MEDIUM - Snow work may be needed")

else:
    st.success("LOW - Snow work is less likely")

#----------------------------------------------------------------------------------
# Make 7-day overview with pandas
forecast_data = {
    "date": dates,
    "Snowfall (cm)": snow_amounts,
    "Snow Work possibility" : predictions
}
forecast_table = pd.DataFrame(forecast_data)

# Show the table with streamlit
st.subheader("7-Day Forecast Overview")
st.dataframe(forecast_table)