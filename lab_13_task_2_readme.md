# Lab 13 - Task 2: EDA & Preprocessing Pipeline

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 13  
**Task:** 2 (Pipeline Setup)

## Objective
To perform quick EDA and build a scikit-learn `ColumnTransformer` + `Pipeline` for numeric and categorical preprocessing without data leakage.

## Files Included
* `lab13_task2_pipeline.py` — Python script defining the preprocessing pipeline.

## Setup & Requirements
* Python 3.x
* `pandas`, `seaborn`, `scikit-learn`

## How to Run
```bash
python lab13_task2_pipeline.py
```

## Task Summary
* Check target distribution, survival rates by `sex` and `pclass`, and duplicate count.
* Build numeric pipeline: median imputation + `StandardScaler`.
* Build categorical pipeline: most-frequent imputation + `OneHotEncoder(handle_unknown="ignore")`.

## Notes
* Fitting preprocessing inside a `Pipeline` after the train-test split prevents data leakage.