"""
LeetCode #621 — Task Scheduler (Medium) | Heap
INTUITION: Most frequent task dictates min time. Greedily schedule
    most frequent available task each round (cycle of n+1 slots).
Time O(n * total), Space O(1)
"""
import heapq
from collections import Counter
def least_interval(tasks, n):
    counts = list(Counter(tasks).values())
    heap = [-c for c in counts]
    heapq.heapify(heap)
    time = 0
    while heap:
        cycle = []
        for _ in range(n + 1):
            if heap: cycle.append(heapq.heappop(heap))
        for cnt in cycle:
            if cnt + 1 < 0:
                heapq.heappush(heap, cnt + 1)
        time += n + 1 if heap else len(cycle)
    return time

if __name__ == "__main__":
    assert least_interval(["A","A","A","B","B","B"], 2) == 8
    assert least_interval(["A","A","A","B","B","B"], 0) == 6
    print("✓ All tests passed")
