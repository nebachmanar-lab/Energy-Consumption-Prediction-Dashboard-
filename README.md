# Energy Consumption Prediction Dashboard

A dashboard to explore energy consumption data and predict consumption with two machine learning models. Built with Flask and Dash.

## Architecture

```text
Raw CSV -> preprocessing.py -> clean CSV -> Dash dashboard
                                  |
Request -> POST /predict_energy -> linear regression + random forest -> JSON
```

## Features

- Pages for the overview, temperature analysis, renewable energy and prediction
- Time features: hour, month and weekend or weekday
- Side-by-side predictions from both models
- Dark theme with a custom colour palette

## Prediction API

`POST /predict_energy`

```json
{
  "Temperature": 22.5,
  "Humidity": 50,
  "Occupancy": 1,
  "SquareFootage": 1200,
  "HVACUsage_On": 1,
  "LightingUsage_On": 0
}
```

The response contains `prediction_lr`, `prediction_rf` and `success`.

## Installation

```bash
pip install flask dash dash-bootstrap-components plotly pandas scikit-learn joblib
```

## Usage

1. Set the input and output paths in `preprocessing.py`, saving the result as `data/energy_consumption_clean.csv`.
2. Run `python preprocessing.py`.
3. Run `python app.py` and open http://127.0.0.1:5000

## Project structure

| File | Role |
|---|---|
| `app.py` | Dashboard, model loading and prediction API |
| `preprocessing.py` | Data cleaning and feature engineering |
| `style.py` | Colour palette and styles |

## Status

The `layouts/`, `callbacks/`, `data/` and `model/` folders are not yet in this repository. They are needed to run the dashboard.
