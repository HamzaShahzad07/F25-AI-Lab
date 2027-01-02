# Lab 13 - Task 3: Stratified Split & Train 4 Models

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 13  
**Task:** 3 (Multi-Model Training)

## Objective
To train and evaluate four different classification models on the same stratified 80/20 train-test split using the preprocessing pipeline.

## Files Included
* `lab13_task3_models.py` — Python script training all four models.

## Setup & Requirements
* Python 3.x
* `scikit-learn`

## How to Run
```bash
python lab13_task3_models.py
```

## Task Summary
* Use `train_test_split(..., test_size=0.2, random_state=42, stratify=y)`.
* Train: Logistic Regression, Decision Tree, Random Forest, and SVM.
* Compute and print test accuracy for each model.

## Notes
* Stratification ensures the class ratio of `survived` stays consistent across train and test sets.