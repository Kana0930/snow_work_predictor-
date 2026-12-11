# Snow Work Predictor
# A snowfall forecast application for snow workers in Rovaniemi, Finland.

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Snow Work Predictor",
    page_icon="❄️",
    layout="wide"
)
# Title
st.title("❄️Snow Work Alert")

st.subheader("7-Day Snowfall Forecast for Rovaniemi, Finland")

# Introduction
st.write(
    """
    Welcome to Snow Work Alert!

    This application provides snowfall forecasts
    for snow workers in Rovaniemi, Finland.

    Check the forecast in the evening and prepare for possible snow work.
    """
)

# Location
st.subheader("📍 Location")

st.write("Rovaniemi, Finland")

st.info(
    "Use the menu on the left to check the daily forecast"
    "and snowfall chart."
)

st.markdown("""
- **Daily Forecast:** Check the snowfall forecast and snow work possibility.
- **Snowfall Chart:** View the 7-day snowfall forecast in a bar chart.
- **About:** Learn about the application and its prediction rules.
""")