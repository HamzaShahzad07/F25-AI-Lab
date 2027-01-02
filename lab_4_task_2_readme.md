# Lab 4 - Task 2: A* Search Algorithm

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 4  
**Task:** 2 (A* Implementation)

## Objective
To implement the A* search algorithm combining path cost `g(n)` and heuristic estimate `h(n)` via `f(n) = g(n) + h(n)`.

## Files Included
* `lab4_astar.py` — Python implementation of A* Search.

## Setup & Requirements
* Python 3.x (uses built-in `heapq`)

## How to Run
```bash
python lab4_astar.py
```

## Task Summary
* Define a weighted graph with admissible heuristic values `h(n)`.
* Use a priority queue ordered by `f(n) = g(n) + h(n)`.
* Return the optimal path, total cost, and number of expanded nodes.

## Notes
* A* guarantees the optimal path if the heuristic `h(n)` is admissible (never overestimates).