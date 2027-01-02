# Lab 8 - Task 1: Student Campus Guide (Mid-Term Integrated Practical)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 8  
**Task:** 1 (Python Program)

## Objective
To build an integrated Student Campus Guide covering at least 4 services and 5+ graph nodes, tested on 3 recognized queries and 1 unknown query.

## Files Included
* `lab8_guide.py` — Python script combining tokenization, keyword rules, and BFS.

## Setup & Requirements
* Python 3.x (uses built-in `re` and `collections.deque`)

## How to Run
```bash
python lab8_guide.py
```

## Task Summary
* Represent the campus map as an unweighted adjacency dictionary (5+ nodes).
* Match user queries to at least 4 campus services.
* Find the shortest path from `Helpdesk` using BFS.
* Handle unrecognized queries gracefully.

## Notes
* BFS assumes every edge has equal distance since the graph is unweighted.