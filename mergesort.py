"""
Top-down Merge Sort
• Guaranteed O(n log n)
• Stable, but uses O(n) extra space
"""
from typing import List

def mergesort(a: List[int]) -> List[int]:
    if len(a) <= 1: 
        return a
    mid = len(a) // 2
    left = mergesort(a[:mid])
    right = mergesort(a[mid:])
    return _merge(left, right)

def _merge(L: List[int], R: List[int]) -> List[int]:
    i = j = 0
    out = []
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            out.append(L[i]); i += 1
        else:
            out.append(R[j]); j += 1
    out.extend(L[i:]); out.extend(R[j:])
    return out
