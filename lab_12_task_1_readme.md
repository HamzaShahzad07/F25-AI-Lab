# Lab 12 - Task 1: AI Coding Agent Prompt

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 12  
**Task:** 1 (Prompt Design)

## Objective
To write a clear, structured prompt for an AI coding agent to generate a pure Python Flask API that serves predictions from `model.pkl`.

## Files Included
* `Lab12_Report.docx` — Contains the finalized prompt text.

## Setup & Requirements
* No programming environment required for this task.

## Task Summary
The prompt specifies:
* Pure Python Flask app (no HTML).
* Load `model.pkl` via `joblib`.
* Create a `/predict` GET endpoint accepting 8 query parameters (`pclass`, `age`, `sibsp`, `parch`, `fare`, `sex_male`, `emb_q`, `emb_s`).
* Validate numeric inputs with `try/except` and return JSON output or error.

## Notes
* Clear constraints in the prompt prevent unnecessary boilerplate or HTML templates.