# Lab 11 - Task 1: Train-Test Split & Model Training

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 11  
**Task:** 1 (Split, Train & Predict)

## Objective
To split the cleaned Titanic dataset into training and testing sets (80/20), train a Random Forest classifier, and generate predictions on unseen test data.

## Files Included
* `lab11_task1_train.py` — Python script for splitting and training the model.
* `cleaned_titanic.csv` — Input cleaned dataset from Lab 10.

## Setup & Requirements
* Python 3.x
* `pandas`, `scikit-learn`

Install requirements:
```bash
pip install pandas scikit-learn
```

## How to Run
```bash
python lab11_task1_train.py
```

## Task Summary
* Load `cleaned_titanic.csv` and separate features `X` and target `y` (`survived`).
* Split data using `train_test_split(test_size=0.2, random_state=42)`.
* Train `RandomForestClassifier` on the training set and predict on the test set.

## Notes
* Using a separate test set prevents overfitting from inflating evaluation results.