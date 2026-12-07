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