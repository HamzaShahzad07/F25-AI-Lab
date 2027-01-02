# Lab 4 - Task 1: Greedy Best-First Search

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 4  
**Task:** 1 (Greedy Search Implementation)

## Objective
To implement Greedy Best-First Search using a heuristic function `h(n)` and a priority queue (`heapq`) to reach the goal node quickly.

## Files Included
* `lab4_greedy.py` — Python implementation of Greedy Best-First Search.

## Setup & Requirements
* Python 3.x (uses built-in `heapq`)

## How to Run
```bash
python lab4_greedy.py
```

## Task Summary
* Define a graph with heuristic values `h(n)` estimating distance to the goal.
* Always expand the node with the lowest heuristic value `h(n)`.
* Print the path found and nodes visited.

## Notes
* Greedy search is fast in many cases, but it does not guarantee the shortest path.