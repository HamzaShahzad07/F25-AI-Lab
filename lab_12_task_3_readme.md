# Lab 12 - Task 3: Run & Test Flask API

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 12  
**Task:** 3 (API Testing)

## Objective
To verify that the Flask API works properly with two valid inputs and handles invalid input safely without crashing.

## Files Included
* `app.py` — Running Flask server.
* `Lab12_Report.docx` — Screenshots/outputs of the 3 test cases.

## Setup & Requirements
* Running Flask server from Task 2.
* Web browser or `curl`.

## Test URLs
1. **Valid Input 1:**
   `http://127.0.0.1:5000/predict?pclass=1&age=25&fare=100&sex_male=0`
   Expected: `{"prediction": 1, "result": "Survived"}`

2. **Valid Input 2:**
   `http://127.0.0.1:5000/predict?pclass=3&age=30&fare=8&sex_male=1`
   Expected: `{"prediction": 0, "result": "Did Not Survive"}`

3. **Invalid Input:**
   `http://127.0.0.1:5000/predict?pclass=abc&age=30&fare=8&sex_male=1`
   Expected: `{"error": "Invalid or missing numeric values"}`

## Notes
* Input validation prevents crashes when users pass text instead of numbers.