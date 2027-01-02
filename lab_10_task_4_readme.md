# Lab 10 - Task 4: Save Processed Dataset

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 10  
**Task:** 4 (Export & Document Changes)

## Objective
To save the cleaned Titanic dataset as a reusable CSV file for Lab 11 and document every preprocessing change made.

## Files Included
* `cleaned_titanic.csv` — Final cleaned dataset ready for model training.

## Setup & Requirements
* Python 3.x
* `pandas`

## How to Run
```bash
clean_df.to_csv("cleaned_titanic.csv", index=False)
```

## Task Summary
* Export the cleaned DataFrame without row indices (`index=False`).
* Summarize changes: duplicate removal, median/mode imputation, and one-hot encoding.

## Notes
* Keep `cleaned_titanic.csv` in the same folder as your Lab 11 scripts.