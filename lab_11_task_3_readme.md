# Lab 11 - Task 3: Interpret Results & Save Model

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 11  
**Task:** 3 (Interpretation & Joblib Export)

## Objective
To interpret the classification metrics and save the trained model to disk using `joblib` for reuse in Lab 12.

## Files Included
* `lab11_task3_save.py` — Python script saving and verifying `model.pkl`.
* `model.pkl` — Serialized trained model file.

## Setup & Requirements
* Python 3.x
* `joblib`, `scikit-learn`

## How to Run
```bash
python lab11_task3_save.py
```

## Task Summary
* Save the trained model using `joblib.dump(model, "model.pkl")`.
* Reload `model.pkl` with `joblib.load()` and verify it predicts on a test sample.
* Document what the accuracy, precision, and recall indicate for survival prediction.

## Notes
* Keep `model.pkl` in the same folder as your Lab 12 Flask app.