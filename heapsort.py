"""
Heapsort implementation (max-heap, in-place)
Author: Lonnell Johnson
Course: MSCS 532 – Data Structures & Algorithm Analysis

Key properties:
• Deterministic O(n log n) time in best/avg/worst cases
• In-place (O(1) extra space), but not stable
"""

from typing import List

def _heapify(a: List[int], n: int, i: int) -> None:
    """Ensure subtree rooted at i is a max-heap (iterative to avoid recursion depth)."""
    while True:
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r

        if largest == i:
            return

        a[i], a[largest] = a[largest], a[i]
        i = largest

def _build_max_heap(a: List[int]) -> None:
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        _heapify(a, n, i)

def heapsort(a: List[int]) -> List[int]:
    """Sort list in ascending order using heapsort and return it (for convenience)."""
    n = len(a)
    _build_max_heap(a)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _heapify(a, end, 0)
    return a

if __name__ == "__main__":
    import random, time
    arr = [random.randint(1, 10_000) for _ in range(20_000)]
    t0 = time.time()
    heapsort(arr)
    print(f"Heapsort on 20k items: {time.time() - t0:.3f}s")
