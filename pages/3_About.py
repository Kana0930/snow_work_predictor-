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