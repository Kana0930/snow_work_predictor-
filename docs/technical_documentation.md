# Technical Documentation

## 1. Project Overview

### 1.1 Application Description

Snow Work Alert is a web application developed using Python and Streamlit.

The application provides a 7-day snowfall forecast for Rovaniemi, Finland. It helps snow workers estimate the possibility of snow work based on the expected snowfall.

Users can check the forecast in the evening to prepare for possible snow work the following morning.

### 1.2 Main Features

The application includes the following features:

- A 7-day snowfall forecast.
- Daily total snowfall calculation.
- Snow work possibility classification (HIGH, MEDIUM, and LOW).
- An interactive date selection feature.
- A 7-day snowfall bar chart.
- A forecast information page explaining the application and its prediction rules.

## 2. Project Structure

The project is organized into several files and folders. Each file has a specific responsibility.

```text
snow-work-predictor/
├── app.py
├── weather.py
├── pages/
│   ├── 1_Daily_Forecast.py
│   ├── 2_Snowfall_Chart.py
│   └── 3_About.py
├── docs/
│   └── technical_documentation.md
├── requirements.txt
└── README.md
```

### 2.1 Main Files and Folders

- **app.py:** The main page of the application. It displays the application title, location, and introduction.
- **weather.py:** Contains functions for retrieving weather data, calculating total snowfall, and determining snow work possibility.
- **pages/:** Contains the three pages of the application: Daily Forecast, Snowfall Chart, and About.
- **docs/:** Contains the technical documentation.
- **requirements.txt:** Lists the Python libraries required to run the application.
- **README.md:** Explains the project, its features, installation, and basic usage.

## 3. Technologies Used

The application is developed using Python and the following technologies.

### 3.1 Python

Python is the main programming language used to develop the application. It handles weather data, snowfall calculations, and snow work possibility predictions.

### 3.2 Streamlit

Streamlit is used to create the web application interface. It displays the forecast information, date selection, tables, and charts.

### 3.3 Pandas

Pandas is used to organize the 7-day forecast data into tables.

### 3.4 Matplotlib

Matplotlib is used to create the 7-day snowfall bar chart.

### 3.5 Open-Meteo API

The Open-Meteo API provides hourly snowfall forecast data for Rovaniemi, Finland. The application retrieves this data and uses it to calculate the daily total snowfall.

## 4. Application Architecture

The application consists of a main page, three additional pages, and a weather module.

### 4.1 Main Page

The application starts from `app.py`. It displays the application title, location, introduction, and information about the available pages.

### 4.2 Weather Module

The `weather.py` module contains functions used by the forecast pages.

It retrieves hourly snowfall data from the Open-Meteo API and provides functions to calculate total snowfall and determine snow work possibility.

### 4.3 Application Pages

The application has three additional pages:

- **Daily Forecast:** Displays the total snowfall and snow work possibility for each of the next seven forecast periods.
- **Snowfall Chart:** Displays the seven-day snowfall forecast as a bar chart and a data table.
- **About:** Explains the application purpose, prediction rules, forecast calculation, and data source.

### 4.4 Data Flow

The application works in the following order:

1. The user opens the application.
2. Streamlit displays the main page and the available pages.
3. The user selects a forecast page.
4. The page retrieves hourly snowfall data from the Open-Meteo API using functions from `weather.py`.
5. The application calculates the total snowfall for each 24-hour forecast period.
6. The Daily Forecast page also determines the snow work possibility based on the total snowfall.
7. Streamlit displays the forecast results as text, tables, and charts.

## 5. Weather Module (weather.py)

The `weather.py` module contains four functions for retrieving weather data and calculating snowfall forecasts.

### 5.1 get_weather_data()

This function retrieves hourly snowfall forecast data from the Open-Meteo API.

It sends an HTTP request to the API, reads the response, and converts the JSON data into a Python dictionary.

### 5.2 get_forecast_period()

This function determines the start and end times of each forecast period.

Each period starts at 6:00 a.m. and ends at 6:00 a.m. the following day. The function returns the start time and end time as datetime objects.

### 5.3 calculate_total_snowfall_for_each_period()

This function calculates the total snowfall during a 24-hour forecast period.

It checks the hourly timestamps and adds the snowfall values that fall within the selected period. The total snowfall is rounded to two decimal places.

### 5.4 get_snowwork_prediction()

This function determines the snow work possibility based on the calculated total snowfall.

It returns one of three categories: HIGH, MEDIUM, or LOW.

The prediction rules are:

- HIGH: 5 cm or more.
- MEDIUM: 2 cm or more but less than 5 cm.
- LOW: Less than 2 cm.

## 6. Daily Forecast Page (pages/1_Daily_Forecast.py)

The Daily Forecast page displays the snowfall forecast and snow work possibility for the next seven days.

### 6.1 Retrieving Weather Data

The page imports the required functions from `weather.py` and retrieves hourly snowfall data from the Open-Meteo API.

It also gets the current date using the Europe/Helsinki time zone.

### 6.2 Calculating the Forecast

The page uses a loop to calculate the total snowfall for seven forecast periods.

For each period, it:

1. Gets the start time and end time.
2. Calculates the total snowfall during the 24-hour period.
3. Determines the snow work possibility.
4. Stores the forecast date, snowfall amount, and prediction in lists.

### 6.3 Selecting a Forecast Date

The user can select a forecast date using Streamlit's `selectbox()` function.

The selected date is used to display the corresponding snowfall amount and snow work possibility.

### 6.4 Displaying Forecast Results

The page uses Streamlit components to display the selected forecast:

- `st.metric()` displays the total snowfall.
- `st.error()` displays HIGH.
- `st.warning()` displays MEDIUM.
- `st.success()` displays LOW.

### 6.5 Seven-Day Forecast Overview

Pandas is used to create a DataFrame containing the forecast date, total snowfall, and snow work possibility for all seven periods.

The forecast overview is displayed using Streamlit's `st.dataframe()` function.

## 7. Snowfall Chart Page (pages/2_Snowfall_Chart.py)

The Snowfall Chart page displays the total snowfall forecast for the next seven days using a bar chart.

### 7.1 Retrieving Weather Data

The page imports the required functions from `weather.py` and retrieves hourly snowfall data from the Open-Meteo API.

It also gets the current date using the Europe/Helsinki time zone.

### 7.2 Calculating Seven-Day Snowfall

The page uses a loop to calculate the total snowfall for each of the seven forecast periods.

For each period, it:

1. Gets the start time and end time.
2. Calculates the total snowfall during the 24-hour period.
3. Stores the forecast date and snowfall amount in lists.

### 7.3 Creating the Bar Chart

Matplotlib is used to create a bar chart showing the total snowfall for each forecast period.

The chart includes:

- Forecast dates on the x-axis.
- Snowfall amounts in centimeters on the y-axis.
- A title describing the seven-day snowfall forecast.

The chart is displayed in the Streamlit application using `st.pyplot()`.

### 7.4 Displaying Snowfall Details

Pandas is used to organize the forecast dates and snowfall amounts into a DataFrame.

The table is displayed using Streamlit's `st.dataframe()` function.

## 8. About Page (pages/3_About.py)

The About page provides information about the Snow Work Alert application.

### 8.1 Application Purpose

This section explains why the application was developed and how it helps snow workers in Rovaniemi, Finland.

It describes how users can check the seven-day snowfall forecast and prepare for possible snow work.

### 8.2 Snow Work Alert Rules

This section explains the three snow work possibility categories:

- HIGH: Snowfall is 5 cm or more.
- MEDIUM: Snowfall is 2 cm or more but less than 5 cm.
- LOW: Snowfall is less than 2 cm.

Streamlit's `st.error()`, `st.warning()`, and `st.success()` functions are used to display the alert levels with different colors.

### 8.3 Forecast Calculation

This section explains how hourly snowfall values are added together during each 24-hour forecast period.

Each period starts at 6:00 a.m. and ends at 6:00 a.m. the following day.

### 8.4 Data Source

The page explains that the application uses hourly snowfall forecast data from the Open-Meteo API.

It also provides a link to the Open-Meteo website.

## 9. Data Source and API

### 9.1 Open-Meteo API

The application uses the Open-Meteo Forecast API to retrieve hourly snowfall forecast data.

The API provides weather forecast data in JSON format, which is processed by the Python application.

### 9.2 Forecast Location

The forecast location is Rovaniemi, Finland.

The application uses the following coordinates:

- Latitude: 66.5039
- Longitude: 25.7294

### 9.3 API Parameters

The API request includes the following parameters:

- `latitude` and `longitude`: Specify the forecast location.
- `hourly=snowfall`: Requests hourly snowfall forecast data.
- `forecast_days=8`: Requests eight days of forecast data to provide enough hourly data for the seven 24-hour forecast periods.
- `timezone=Europe/Helsinki`: Sets the forecast timestamps to Finnish local time.

### 9.4 Data Processing

The API returns hourly timestamps and snowfall values.

The application uses the timestamps to select the snowfall values belonging to each 24-hour forecast period.

The snowfall values are measured in centimeters (cm).

### 9.5 Data Source Link

Official Open-Meteo website:

https://open-meteo.com/

## 10. Forecast Calculation and Prediction Rules

### 10.1 Forecast Period

The application calculates snowfall for seven forecast periods.

Each forecast period:

- Starts at 6:00 a.m.
- Ends at 6:00 a.m. the following day.
- Covers 24 hours.

The application uses the Europe/Helsinki time zone to determine the current date and forecast periods.

### 10.2 Total Snowfall Calculation

The total snowfall is calculated by adding all hourly snowfall values within each 24-hour forecast period.

The application checks each hourly timestamp and includes the snowfall value when the timestamp is equal to or later than the start time and earlier than the end time.

The total is rounded to two decimal places.

### 10.3 Snow Work Possibility Classification

After calculating the total snowfall, the application determines the snow work possibility.

The classification is based on the following rules:

| Total Snowfall | Snow Work Possibility |
|---|---|
| 5 cm or more | HIGH |
| 2 cm or more but less than 5 cm | MEDIUM |
| Less than 2 cm | LOW |

### 10.4 Prediction Limitations

The snow work possibility is a simple estimate based on forecast snowfall amounts.

It is not a statistically calculated probability and does not guarantee that snow work will be required.

Actual work requirements may depend on weather conditions and work arrangements.

## 11. Installation and Usage

### 11.1 Requirements

The application requires:

- Python 3.9 or later.
- An internet connection.
- The Python libraries listed in `requirements.txt`.

### 11.2 Installation

Follow these steps to install the application:

1. Clone the project repository from GitHub.
2. Open the project folder.
3. Install the required libraries by running:

   ```bash
   pip install -r requirements.txt
   ```

### 11.3 Running the Application

Start the application by running the following command in the project folder:

```bash
streamlit run app.py
```

Streamlit opens the application in a web browser.

### 11.4 Basic Usage

1. Open Snow Work Alert in a web browser.
2. Check the main page for application information.
3. Select **Daily Forecast** to view the seven-day snowfall forecast.
4. Choose a forecast date to see the total snowfall and snow work possibility.
5. Select **Snowfall Chart** to compare snowfall amounts in a bar chart.
6. Select **About** to learn about the application and its prediction rules.

## 12. Limitations and Future Improvements

### 12.1 Current Limitations

The application has some limitations:

- The forecast is based on weather data provided by the Open-Meteo API.
- An internet connection is required to retrieve weather forecast data.
- The snow work possibility is estimated using simple snowfall thresholds.
- The application does not guarantee that snow work will be required.
- The application currently provides forecasts only for Rovaniemi, Finland.

### 12.2 Future Improvements

The application could be improved in the future by adding:

- Support for selecting different forecast locations.
- More detailed weather information, such as temperature and wind.
- Improved error handling when the API is unavailable.
- Notifications when snowfall reaches a selected threshold.
- More detailed forecast visualizations.