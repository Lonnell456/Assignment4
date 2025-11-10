"""
Randomized Quicksort
• Expected O(n log n), worst-case O(n^2)
• In-place partitioning
"""
import random
from typing import List

def _partition(a: List[int], lo: int, hi: int) -> int:
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[hi] = a[hi], a[i+1]
    return i + 1

def _rand_partition(a: List[int], lo: int, hi: int) -> int:
    k = random.randint(lo, hi)
    a[k], a[hi] = a[hi], a[k]
    return _partition(a, lo, hi)

def _quicksort(a: List[int], lo: int, hi: int) -> None:
    if lo < hi:
        p = _rand_partition(a, lo, hi)
        _quicksort(a, lo, p - 1)
        _quicksort(a, p + 1, hi)

def quicksort(a: List[int]) -> List[int]:
    _quicksort(a, 0, len(a) - 1)
    return a
