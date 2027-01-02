# Lab 3 - Task 1: Breadth-First Search (BFS)

**Course:** Artificial Intelligence Lab (CS4944)  
**Lab:** 3  
**Task:** 1 (BFS Implementation)

## Objective
To implement Breadth-First Search (BFS) using a queue (`deque`) to find the shortest path (in number of steps) in an unweighted graph.

## Files Included
* `lab3_bfs.py` — Python implementation of BFS.

## Setup & Requirements
* Python 3.x (uses built-in `collections.deque`)

## How to Run
```bash
python lab3_bfs.py
```

## Task Summary
* Represent the graph as an adjacency dictionary.
* Traverse level by level using a FIFO queue.
* Track visited nodes to avoid cycles and return the path from start to goal.

## Notes
* BFS guarantees the shortest path only when all edges have equal cost.