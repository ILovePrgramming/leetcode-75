"""
LeetCode #215 — Kth Largest Element in Array (Medium) | Heap
INTUITION: Min-heap of size k. After all elements, top = kth largest.
Time O(n log k), Space O(k)
"""
import heapq
def find_kth_largest(nums, k):
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

if __name__ == "__main__":
    assert find_kth_largest([3,2,1,5,6,4], 2) == 5
    assert find_kth_largest([3,2,3,1,2,4,5,5,6], 4) == 4
    print("✓ All tests passed")
