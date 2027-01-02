# Lab 13 - Task 5: Flask App for Saved Pipeline

**Course:** Artificial Intelligence Lab (CS4944)

**Lab:** 13

**Task:** 5 (Deployment & Testing)

## Objective

To deploy `best_titanic_pipeline.pkl` using a pure Python Flask API (no HTML) and verify it with valid and invalid test cases.

## Files Included

* `app.py` — Flask API loading the saved pipeline.

* `best_titanic_pipeline.pkl` — Saved pipeline from Task 4.

## Setup & Requirements

* Python 3.x

* `flask`, `joblib`, `pandas`, `scikit-learn`

## How to Run

```
python app.py

```

## Test URLs

1. **Valid Input 1:**
   `http://127.0.0.1:5000/predict?pclass=1&sex=female&age=28&fare=80&embarked=C`
   Expected: `{"prediction": 1, "result": "Survived"}`

2. **Valid Input 2:**
   `http://127.0.0.1:5000/predict?pclass=3&sex=male&age=30&fare=8&embarked=S`
   Expected: `{"prediction": 0, "result": "Did Not Survive"}`

3. **Invalid Input:**
   `http://127.0.0.1:5000/predict?pclass=xyz&sex=male&age=30&fare=10`
   Expected: `{"error": "Invalid or missing passenger data"}`

## Notes

* Input data is wrapped in a `pandas.DataFrame` so column names match the `ColumnTransformer` used during training.