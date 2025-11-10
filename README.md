# Assignment 4 — Heap Data Structures: Implementation, Analysis, and Applications

This repository contains:
- `heapsort.py` — in-place max-heap Heapsort
- `quicksort.py` — randomized Quicksort (for comparison)
- `mergesort.py` — merge sort (stable, O(n) space)
- `benchmark_sorts.py` — produces `Sort_Benchmarks.csv` across sizes & distributions
- `priority_queue.py` — array-based binary-heap priority queue with `Task` objects
- `scheduler_sim.py` — small simulation showing the priority queue in action
- Report: `Assignment_4_Report.docx` (APA-styled, human-written narrative)

## How to run
```bash
python3 benchmark_sorts.py     # writes Sort_Benchmarks.csv
python3 scheduler_sim.py       # prints execution order + avg wait
```

### Notes
- Heapsort is O(n log n) in best/avg/worst; in-place (O(1) extra space), not stable.
- Quicksort is usually the fastest on random data but can degrade to O(n^2).
- Merge sort is stable and O(n log n) always, but requires O(n) extra memory.
