# Lab 6 - Task 3: TF-IDF Retrieval & Metrics (Advanced)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 6  
**Task:** 3 (Information Retrieval)

## Objective
To retrieve the most relevant text chunks for a user query using TF-IDF and cosine similarity, and evaluate top-k results.

## Files Included
* `lab6_task3.py` — Python script for TF-IDF vectorization and retrieval.

## Setup & Requirements
* Python 3.x
* `scikit-learn`

Install requirement:
```bash
pip install scikit-learn
```

## How to Run
```bash
python lab6_task3.py
```

## Task Summary
* Convert text chunks and queries into TF-IDF vectors.
* Compute cosine similarity and return the top-3 matching chunks.
* Note limitations with synonyms and unrelated queries.

## Notes
* TF-IDF matches exact shared words and may still return top results with low scores for unrelated queries.