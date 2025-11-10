"""
Empirical comparison for Heapsort vs Quicksort vs Merge Sort
Generates CSV with times across sizes and distributions.
"""
import csv, random, time, math
from typing import List, Callable
from heapsort import heapsort
from quicksort import quicksort
from mergesort import mergesort

def gen_data(n: int, dist: str) -> List[int]:
    if dist == "random":
        return [random.randint(1, 1_000_000) for _ in range(n)]
    if dist == "sorted":
        return list(range(n))
    if dist == "reverse":
        return list(range(n, 0, -1))
    raise ValueError("Unknown distribution")

def timed(fn: Callable[[List[int]], List[int]], arr: List[int]) -> float:
    t0 = time.time()
    fn(arr)
    return time.time() - t0

def run():
    sizes = [1000, 5000, 10000]
    dists = ["random", "sorted", "reverse"]
    algos = [
        ("heapsort", lambda a: heapsort(a)),
        ("quicksort_rand", lambda a: quicksort(a)),
        ("mergesort", lambda a: mergesort(a)),
    ]

    with open("Sort_Benchmarks.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "distribution", "algorithm", "seconds"])
        for n in sizes:
            for d in dists:
                base = gen_data(n, d)
                for name, fn in algos:
                    arr = list(base)  # copy
                    dt = timed(fn, arr)
                    w.writerow([n, d, name, f"{dt:.6f}"])
                    print(f"n={n:<6} dist={d:<7} {name:<14} {dt:.6f}s")

if __name__ == "__main__":
    run()
