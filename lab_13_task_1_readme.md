# Lab 13 - Task 1: Load Titanic Dataset & Inspect

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 13  
**Task:** 1 (Dataset Loading)

## Objective
To load the Titanic dataset and inspect its rows, shape, columns, data types, and missing values.

## Files Included
* `lab13_task1_load.py` — Python script for initial inspection.

## Setup & Requirements
* Python 3.x
* `pandas`, `seaborn`

## How to Run
```bash
python lab13_task1_load.py
```

## Task Summary
* Load dataset via `seaborn.load_dataset("titanic")` (or Kaggle `train.csv`).
* Print `head()`, `tail()`, `shape`, `columns`, `dtypes`, and `isnull().sum()`.
* Identify target (`survived`) and input features.

## Notes
* Dataset contains 891 rows with missing values in `age` (177) and `embarked` (2).