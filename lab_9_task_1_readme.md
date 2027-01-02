# Lab 9 - Task 1: Data Gathering & Loading

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 9  
**Task:** 1 (Load Dataset & Inspect Structure)

## Objective
To load the Titanic dataset into pandas and inspect its basic structure, target variable, and input features before any preprocessing or modeling.

## Files Included
* `lab9_load.py` — Python script to load and inspect the Titanic dataset.

## Setup & Requirements
* Python 3.x
* `pandas`, `seaborn`

Install requirements:
```bash
pip install pandas seaborn
```

## How to Run
```bash
python lab9_load.py
```

## Task Summary
* Load the Titanic dataset via `seaborn` (or local `train.csv` from Kaggle).
* Display `head()`, `tail()`, `shape`, and column names.
* Identify the target column (`survived`) and useful feature columns.

## Notes
* No model is trained in this lab. Avoid leaky columns like `alive` that duplicate `survived`.