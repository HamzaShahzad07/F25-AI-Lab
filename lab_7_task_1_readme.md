# Lab 7 - Task 1: Campus Helpdesk Assistant (Revision of Labs 1–6)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 7  
**Task:** 1 (Integrated Helpdesk Program & PEAS)

## Objective
To combine rules (Lab 1), PEAS (Lab 2), BFS graph search (Lab 3), and basic tokenization (Lab 6) into a single Campus Helpdesk Assistant.

## Files Included
* `lab7_helpdesk.py` — Python script implementing keyword matching and BFS routing.
* `Lab7_Report.docx` — Contains PEAS table, concept mapping, and test outputs.

## Setup & Requirements
* Python 3.x (uses built-in `re` and `collections.deque`)

## How to Run
```bash
python lab7_helpdesk.py
```

## Task Summary
* Match student text queries to campus services using regex tokenization and keywords.
* Use BFS to find the shortest route from `Helpdesk` to the target location.
* Return a safe fallback message for unknown queries.
* Include a PEAS table and identify concepts reused from Labs 1–6.

## Notes
* Keyword matching fails on synonyms or queries with conflicting service keywords.