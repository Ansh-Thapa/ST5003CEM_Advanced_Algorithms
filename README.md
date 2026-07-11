Name: Ansh Thapa
SID: 240354
Coventry ID: 15938200

# ST5003CEM - Advanced Algorithms Coursework
Individual coursework implementing advanced data structures, graph algorithms, algorithmic paradigms, NP-hard heuristics, and concurrent programming.

**Module:** Advanced Algorithms (ST5003CEM)
**Credit:** 10 | **Word Count:** 2000 | **Pass mark:** 40%

---

## Project Structure

```
Project
├── task1_data_structures/
│   ├── city.py
│   ├── bst.py
│   ├── avl_tree.py
│   ├── min_heap.py
│   ├── hash_table.py
│   ├── benchmark.py
│   └── results/
├── task2_graph_algorithms/
│   ├── graph.py
│   ├── dijkstra.py
│   ├── prim.py
│   ├── bellman_ford.py
│   ├── benchmark.py
│   └── results/
├── task3_algorithmic_strategies/
│   ├── dp_<chosen_problem>.py
│   ├── greedy_<chosen_problem>.py
│   └── backtracking_<chosen_problem>.py
├── task4_nphard_heuristics/
│   ├── <chosen_problem>.py
│   ├── heuristic1_<name>.py
│   └── heuristic2_<name>.py
├── task5_concurrent/
│   ├── sequential_baseline.py
│   ├── parallel_version.py
│   ├── benchmark.py
│   └── results/
├── tests/
│   └── test_<module>.py
├── requirements.txt
├── .gitignore
└── README.md
```
---

## Tasks Overview

### Task 1: Advanced Data Structures (25 marks)
- BST, AVL tree, Min-Heap, Hash Table for city location storage (coords, population, distance).
- Theoretical Big-O for insert/delete/search per structure + discuss constant factor.
- Empirical benchmarks at n = 100 / 1,000 / 10,000. Wall-clock timing.
- Compare theory vs actual (graphs + tables, saved in `task1_data_structures/results/`). Justify best structure per use case.

### Task 2: Graph Algorithms & Pathfinding (30 marks)
- Weighted directed graph model of transport network (adjacency list/matrix — justify).
- Dijkstra (shortest path), Prim's (MST), Bellman-Ford (negative weights + cycle detection).
- Compare time/space complexity, dense vs sparse suitability, negative-weight handling.
- Report Big-O **and** observed constant factor separately. Include execution visualisations in `task2_graph_algorithms/results/`.

### Task 3: Algorithmic Strategies (25 marks)
Pick ONE per paradigm from the approved lists:
- **DP (10 marks):** _[fill in chosen problem]_ — subproblems, recurrence, memo/tabulation strategy, complexity + hidden constant.
- **Greedy (7 marks):** _[fill in chosen problem]_ — state greedy choice, prove/disprove optimality, compare vs exact approach.
- **Backtracking (8 marks):** _[fill in chosen problem]_ — pruning strategy, exponential worst-case vs practical search space reduction.

### Task 4: NP-Hard Problem & Heuristics (10 marks)
- Chosen problem: _[fill in]_ — explain NP-hardness with a known reduction.
- Implement ≥2 heuristics (Greedy / Local Search / GRASP / Simulated Annealing).
- Compare solution quality vs runtime; discuss quality-cost trade-off.

### Task 5: Concurrent Programming (10 marks)
- Concurrent version of an earlier algorithm — parallel BFS/DFS traversal over the Task 2 graph, or parallel sorting of the Task 1 city dataset (final choice confirmed when this task is built).
- Implemented in Python using the `threading` module (the brief allows "pthreads or an equivalent threading library" — `threading` is our equivalent).
- Thread safety via `threading.Lock` / `threading.Condition` around shared state (critical sections identified explicitly in code comments and the report).
- Speedup measured against the sequential version at 1 / 2 / 4 / 8 threads; results plotted in `task5_concurrent/results/`.
- Report discusses why speedup plateaus or reverses at higher thread counts — covering lock contention and Python's GIL as the dominant overhead, alongside thread-creation cost.

---

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Running

```powershell
python task1_data_structures\benchmark.py
pytest tests\
```

---

## Notes
- All 5 problem choices (Task 3 DP/Greedy/Backtracking, Task 4 NP-hard) must come from the approved lists only.
- Marking weighs: Implementation, Algorithm Design, Complexity Analysis, Academic Writing, Critical Evaluation.
- Report must be independent work — cite all sources, disclose any AI tool use per academic integrity policy.