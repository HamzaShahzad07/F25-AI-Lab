# Lab 12 - Task 2: Pure Python Flask API (`app.py`)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 12  
**Task:** 2 (Flask Web App)

## Objective
To build a pure Python Flask web API (without HTML) that loads `model.pkl` and serves Titanic survival predictions as JSON.

## Files Included
* `app.py` — Flask application file.
* `model.pkl` — Trained model from Lab 11.

## Setup & Requirements
* Python 3.x
* `flask`, `joblib`, `scikit-learn`

Install requirements:
```bash
pip install flask joblib scikit-learn
```

## How to Run
```bash
python app.py
```

## Task Summary
* Load `model.pkl` once at startup.
* Read query parameters from `request.args` in `/predict`.
* Convert values to `float`, run `model.predict()`, and return JSON response.
* Handle missing or invalid values with a `400` error JSON.

## Notes
* Runs locally on `http://127.0.0.1:5000` by default.