# Lab 1: Introduction to AI & Paradigms

**Course:** Artificial Intelligence Lab (CS4944)  
**Week:** 1  
**CLO Mapping:** CLO1 (C2: Understand)

## Objective
To understand what constitutes Artificial Intelligence through historical milestones and modern compute trends, and to distinguish symbolic/rule-based AI from probabilistic/data-driven AI using a scholarship screening example.

## Files Included
- `lab1_compare.py` — Compares a simple symbolic rule-based checker with a probability threshold checker on four test cases.
- `lab1_rules.py` — Extended rule-based system with two additional transparent conditions tested on four cases (pass, failure of each new condition, and threshold boundary).
- `Lab1_Report.docx` — Lab report containing the sourced AI timeline, disagreement table, test results, conversational-test comparison, failure/edge-case analysis, and reflections.

## Setup & Requirements
- Python 3.x (no external libraries required)

Check your Python version:
```bash
python --version
```

## How to Run
Navigate to the `lab1` folder (or wherever your files are saved) and run:

```bash
python lab1_compare.py
python lab1_rules.py
```

## Lab Tasks Summary
1. **AI Historical Timeline (in report):**  
   A chronological timeline with at least five AI milestones, including one AI-winter period and one modern compute/data milestone, each with year/period, event, one-sentence significance, and source.
2. **Extended Rule-Based System (`lab1_rules.py`):**  
   Retains `score >= 70` and document completeness, adds two explicit conditions, and tests four cases (pass, fail condition 1, fail condition 2, and exact boundary `score = 70`), printing inputs, expected result, actual result, and reason.
3. **Conversational Test vs. General Intelligence (in report):**  
   A short comparison using the scholarship case explaining what a conversational test observes, what it does not prove, one example of fluent but incorrect reasoning, and an additional test for reliable task performance.

## Expected Output (`lab1_compare.py`)
```text
case | symbolic | threshold | disagreement
complete_high | Review | Review | False
complete_low | Hold | Review | True
incomplete_high | Hold | Review | True
boundary | Review | Review | False
```

## Notes & Assumptions
- All thresholds (e.g., `score >= 70`, `probability >= 0.70`) are synthetic lab assumptions for demonstration only.
- No real machine learning model is trained in this lab, and no private/personal data is included.