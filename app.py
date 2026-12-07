# Snow Work Predictor
# A snowfall forecast application for snow workers in Rovaniemi, Finland.

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Snow Work Predictor",
    page_icon="❄️",
    layout="wide"
)

# Application title
st.title("❄️ Snow Work Predictor")

st.subheader("7-Day Snowfall Forecast for Rovaniemi, Finland")

# Application description
st.write(
    "Snow Work Predictor helps snow workers in Rovaniemi "
    "check the snowfall forecast and prepare for possible snow work."
)

st.write(
    "Check the forecast in the evening "
    "to plan for the following morning."
)

# Available pages
st.header("Explore the Application")

st.write("Use the pages in the sidebar to explore the application.")

st.markdown("""
- **Daily Forecast:** Check the snowfall forecast and snow work possibility.
- **Snowfall Chart:** View the 7-day snowfall forecast in a bar chart.
- **About:** Learn about the application and its prediction rules.
""")