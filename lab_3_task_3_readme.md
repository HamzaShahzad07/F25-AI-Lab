# Lab 3 - Task 3: Uniform Cost Search (UCS)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 3  
**Task:** 3 (UCS Implementation)

## Objective
To implement Uniform Cost Search (UCS) using a priority queue (`heapq`) to find the least-cost path in a weighted graph.

## Files Included
* `lab3_ucs.py` — Python implementation of UCS.

## Setup & Requirements
* Python 3.x (uses built-in `heapq`)

## How to Run
```bash
python lab3_ucs.py
```

## Task Summary
* Define a weighted graph with non-negative edge costs.
* Always expand the node with the lowest cumulative path cost `g(n)`.
* Return both the optimal path and the total cost.

## Notes
* UCS guarantees the optimal path as long as all edge costs are non-negative.