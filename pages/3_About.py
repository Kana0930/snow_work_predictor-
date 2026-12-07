import streamlit as st

# Page configuration
st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

# Page title
st.title("ℹ️ About Snow Work Predictor")

st.write(
    "Snow Work Predictor is an application "
    "that helps snow workers in Rovaniemi, Finland "
    "check snowfall forecasts and the possibility of snow work."
)

# Application purpose
st.header("Application Purpose")

st.write(
    "This application helps snow workers in Rovaniemi "
    "plan their work by checking the expected snowfall "
    "for the next 7 days."
)

st.write(
    "Users can check the forecast in the evening "
    "to prepare for possible snow work the following morning."
)

# Snow work prediction rules
st.header("Snow Work Prediction Rules")

st.write(
    "The possibility of snow work is estimated "
    "based on the total snowfall during a 24-hour period."
)

st.subheader("Prediction Levels")

st.error("HIGH: Snowfall is 5 cm or more.")
st.warning( "MEDIUM: Snowfall is 2 cm or more but less than 5 cm.")
st.success("LOW: Snowfall is less than 2 cm.")


# Forecast calculation
st.header("Forecast Calculation")

st.write(
    "The total snowfall is calculated by adding "
    "the hourly snowfall values during a 24-hour period."
)

st.write(
    "Each forecast period starts at 6:00 a.m. "
    "and ends at 6:00 a.m. the following day."
)

st.write(
    "The forecast covers the next 7 days "
    "and uses weather data from Open-Meteo."
)

# Data source
st.header("Data Source")

st.write(
    "Weather forecast data is provided by Open-Meteo."
)

st.write(
    "The application uses hourly snowfall forecast data "
    "for Rovaniemi, Finland."
)

st.write(
    "The weather data is retrieved through the Open-Meteo API."
)

st.markdown(
    "[Open-Meteo Website](https://open-meteo.com/)"
)