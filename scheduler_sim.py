"""
Simple priority scheduler simulation using PriorityQueue.
We simulate tasks arriving with priorities, then "process" them in priority order.
Metrics reported: order of execution and average wait time (toy example).
"""
import random, time
from typing import List, Tuple
from priority_queue import PriorityQueue, Task

def simulate(num_tasks: int = 20) -> Tuple[List[str], float]:
    pq = PriorityQueue()
    created = []
    start = time.time()
    for i in range(num_tasks):
        pr = random.randint(1, 100)
        task = Task(priority=pr, task_id=f"T{i}", arrival_time=time.time())
        pq.insert(task)
        created.append(task)

    # process
    order = []
    current = time.time()
    waits = []
    while not pq.is_empty():
        t = pq.extract_max()
        order.append(f"{t.task_id}(p={t.priority})")
        waits.append(current - t.arrival_time)
        current += 0.001  # pretend we spent time

    avg_wait = sum(waits) / len(waits) if waits else 0.0
    return order, avg_wait

if __name__ == "__main__":
    order, avg = simulate(10)
    print("Execution order:", " -> ".join(order))
    print(f"Average wait: {avg:.6f}s")
