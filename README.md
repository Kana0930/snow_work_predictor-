# Snow Work Predictor

A 7-day snowfall forecast application for snow workers in Rovaniemi, Finland.

## About the Project

Snow Work Predictor helps snow workers check the snowfall forecast and prepare for possible snow work. 

Uses can check the forecast in the evening to plan for the following morning.

## Features

- 7-day snowfall forecast
- Daily total snowfall display
- Snow work possibility prediction
- 7-day snowfall bar chart
- Information about the application and prediction rules

## Prediction Rules

The possibility of snow work is determined by the total snowfall during a 24-hour period.

| Snowfall | Possibility of Snow Work |
|---|---|
| 5 cm or more | HIGH |
| 2 cm or more, but less than 5 cm | MEDIUM |
| Less than 2 cm | LOW |

## Forecast Calculation

The total snowfall is calculated by adding the hourly snowfall values during a 24-hour period.

- Each forecast period starts at 6:00 a.m.
- Each forecast period ends at 6:00 a.m. the following day.
- The forecast covers 7 days.
- The displayed date represents the following morning.

Weather forecast data is provided by Open-Meteo.
