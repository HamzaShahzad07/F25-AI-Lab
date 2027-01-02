# Lab 10 - Task 1: EDA Report

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 10  
**Task:** 1 (Exploratory Data Analysis)

## Objective
To generate an exploratory data analysis (EDA) report on the Titanic dataset to understand data types, summary statistics, missing values, and duplicates.

## Files Included
* `lab10_task1_eda.py` — Python script printing the EDA report.

## Setup & Requirements
* Python 3.x
* `pandas`, `seaborn`

## How to Run
```bash
python lab10_task1_eda.py
```

## Task Summary
* Print dataset `shape` and `columns`.
* Run `info()` and `describe()`.
* Count missing values per column and total duplicate rows.

## Notes
* Key findings: `age` has 177 missing values, `embarked` has 2 missing values, and there are 111 duplicate rows in the selected subset.