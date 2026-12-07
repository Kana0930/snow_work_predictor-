import streamlit as st
from weather import get_weather_data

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

