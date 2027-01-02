# Lab 6 - Task 1: Text Tokenization (Beginner)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 6  
**Task:** 1 (Tokenization & Matching)

## Objective
To compare basic whitespace splitting and regex tokenization for processing user text queries.

## Files Included
* `lab6_task1.py` — Python script for tokenization and keyword matching.

## Setup & Requirements
* Python 3.x (uses built-in `re`)

## How to Run
```bash
python lab6_task1.py
```

## Task Summary
* Tokenize sample text using whitespace splitting and regex.
* Normalize text to lowercase before matching.
* Compare how punctuation, contractions, and paraphrasing affect matching.

## Notes
* Whitespace splitting keeps punctuation attached to words, while regex breaks contractions like "can't".