"""
Binary-heap Priority Queue (max-heap) for scheduling
Operations:
• insert(task) – O(log n)
• extract_max() – O(log n)
• increase_key(task_id, new_priority) – O(log n) typical (with index map)
• is_empty() – O(1)
"""
from dataclasses import dataclass, field
from typing import Any, List, Dict, Optional
import time

@dataclass(order=True)
class Task:
    priority: int
    task_id: str = field(compare=False)
    arrival_time: float = field(default_factory=time.time, compare=False)
    deadline: Optional[float] = field(default=None, compare=False)
    payload: Any = field(default=None, compare=False)

class PriorityQueue:
    def __init__(self) -> None:
        self._heap: List[Task] = []
        self._pos: Dict[str, int] = {}  # task_id -> index in heap

    def _parent(self, i): return (i - 1) // 2
    def _left(self, i): return 2 * i + 1
    def _right(self, i): return 2 * i + 2

    def _swap(self, i, j):
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]
        self._pos[self._heap[i].task_id] = i
        self._pos[self._heap[j].task_id] = j

    def _sift_up(self, i):
        while i > 0 and self._heap[self._parent(i)] < self._heap[i]:
            self._swap(i, self._parent(i))
            i = self._parent(i)

    def _sift_down(self, i):
        n = len(self._heap)
        while True:
            largest = i
            l, r = self._left(i), self._right(i)
            if l < n and self._heap[l] > self._heap[largest]:
                largest = l
            if r < n and self._heap[r] > self._heap[largest]:
                largest = r
            if largest == i: break
            self._swap(i, largest)
            i = largest

    def insert(self, task: Task) -> None:
        self._heap.append(task)
        idx = len(self._heap) - 1
        self._pos[task.task_id] = idx
        self._sift_up(idx)

    def extract_max(self) -> Task:
        if not self._heap:
            raise IndexError("extract_max from empty queue")
        self._swap(0, len(self._heap) - 1)
        max_task = self._heap.pop()
        del self._pos[max_task.task_id]
        if self._heap:
            self._sift_down(0)
        return max_task

    def increase_key(self, task_id: str, new_priority: int) -> None:
        i = self._pos.get(task_id)
        if i is None: 
            raise KeyError(f"Task {task_id} not found")
        if new_priority <= self._heap[i].priority:
            return  # no-op (or use decrease_key for lowering)
        self._heap[i].priority = new_priority
        self._sift_up(i)

    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def __len__(self): 
        return len(self._heap)
