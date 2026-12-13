# Snow Work Alert

A 7-day snowfall forecast application for snow workers in Rovaniemi, Finland.

## About the Project

Snow Work Alert helps snow workers check the snowfall forecast and prepare for possible snow work.

Users can check the forecast in the evening to plan for the following morning.

## Features

- 7-day snowfall forecast
- Daily total snowfall display
- Snow work possibility classification
- Interactive forecast date selection
- 7-day snowfall bar chart
- Information about the application and prediction rules

## Screenshots

### Home Page

![Snow Work Alert Home Page](screenshots/home.png)

### Daily Forecast

![Daily Forecast](screenshots/daily_forecast.png)

### Snowfall Chart

![Snowfall Chart](screenshots/snowfall_chart.png)

## Prediction Rules

The snow work possibility is estimated based on the total snowfall during a 24-hour period.

| Snowfall | Possibility of Snow Work |
|---|---|
| 5 cm or more | HIGH |
| 2 cm or more, but less than 5 cm | MEDIUM |
| Less than 2 cm | LOW |

These categories are simple estimates based on snowfall amounts. They do not represent statistically calculated probabilities or guarantee that snow work will be required.

## Forecast Calculation

The total snowfall is calculated by adding the hourly snowfall values during a 24-hour period.

- Each forecast period starts at 6:00 a.m.
- Each forecast period ends at 6:00 a.m. the following day.
- The forecast covers 7 periods.
- The displayed date represents the following morning.

Weather forecast data is provided by Open-Meteo.

## Project Structure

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

## Libraries and Technologies

This application is built using Python and the following technologies:

- **Python:** Used for application logic and snowfall calculations.
- **Streamlit:** Used to create the web application.
- **Pandas:** Used to organize forecast data into tables.
- **Matplotlib:** Used to create the snowfall bar chart.
- **Open-Meteo API:** Used to retrieve hourly snowfall forecast data.

## Data Source

Weather forecast data is provided by the Open-Meteo API.

The application uses hourly snowfall forecast data for Rovaniemi, Finland.

[Open-Meteo Website](https://open-meteo.com/)

## How to Run

### Requirements

- Python 3.9 or later
- An internet connection

### Installation

1. Clone this repository or download it as a ZIP file.
2. Open the project folder.
3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment.

   **Windows:**

   ```bash
   .venv\Scripts\activate
   ```

   **Mac / Linux:**

   ```bash
   source .venv/bin/activate
   ```

5. Install the required libraries:

   ```bash
   python -m pip install -r requirements.txt
   ```

### Run the Application

Start the application using:

```bash
python -m streamlit run app.py
```

The application will open in your web browser.


### Stop the Application

Press `Ctrl + C` in the terminal to stop the application.

To deactivate the virtual environment, enter:

```bash
deactivate
```

## How to Use

1. Open Snow Work Alert.
2. Check the main page for application information.
3. Select **Daily Forecast** to view the 7-day snowfall forecast.
4. Choose a forecast date to see the total snowfall and snow work possibility.
5. Select **Snowfall Chart** to compare snowfall amounts in a bar chart.
6. Select **About** to learn more about the application and its prediction rules.

## Technical Documentation

For more detailed information about the application structure, technologies, calculations, and implementation, see:

[Technical Documentation](docs/technical_documentation.md)