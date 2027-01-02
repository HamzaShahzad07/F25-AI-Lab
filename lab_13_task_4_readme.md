# Lab 13 - Task 4: Compare Models & Save Best Pipeline

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 13  
**Task:** 4 (Comparison & Export)

## Objective
To compare the test accuracy of all four models in a table and save the best-performing full pipeline with `joblib`.

## Files Included
* `lab13_task4_save.py` — Python script comparing models and saving `best_titanic_pipeline.pkl`.
* `best_titanic_pipeline.pkl` — Serialized best pipeline.

## Setup & Requirements
* Python 3.x
* `joblib`, `scikit-learn`

## How to Run
```bash
python lab13_task4_save.py
```

## Task Summary
* Print a comparison table of test accuracy for all four models.
* Select the model with the highest test accuracy.
* Export the entire fitted `Pipeline` (preprocessing + classifier) to `best_titanic_pipeline.pkl`.

## Notes
* Saving the full pipeline ensures new data passed in Flask gets the exact same imputation and scaling.