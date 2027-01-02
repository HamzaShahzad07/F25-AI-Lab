# Lab 6 - Task 2: Text Chunking (Intermediate)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 6  
**Task:** 2 (Chunking)

## Objective
To split documents into smaller chunks using fixed word-windows and sentence-aware splitting.

## Files Included
* `lab6_task2.py` — Python script demonstrating document chunking methods.

## Setup & Requirements
* Python 3.x (uses built-in `re`)

## How to Run
```bash
python lab6_task2.py
```

## Task Summary
* Split sample policy or FAQ text using fixed-size word windows.
* Compare with sentence-aware chunking.
* Observe where context or sentence meaning gets cut off.

## Notes
* Fixed word-windows often cut sentences in the middle, separating rules from their exceptions.