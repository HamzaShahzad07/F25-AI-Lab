# Lab 10 - Task 3: Data Cleaning & Preprocessing

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 10  
**Task:** 3 (Cleaned Copy)

## Objective
To create a cleaned copy of the Titanic dataset by removing duplicates, handling missing values, fixing data types, and encoding categorical variables.

## Files Included
* `lab10_task3_clean.py` — Python script for data cleaning and encoding.

## Setup & Requirements
* Python 3.x
* `pandas`, `seaborn`

## How to Run
```bash
python lab10_task3_clean.py
```

## Task Summary
* Drop exact duplicate rows.
* Fill missing `age` values with the median and `embarked` values with the mode.
* Convert `sex` and `embarked` to numeric columns using one-hot encoding (`pd.get_dummies`).

## Notes
* Filling missing ages with the median preserves row count, though it slightly reduces natural variation.