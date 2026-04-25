"""LeetCode #435 — Non-overlapping Intervals (Medium) | Intervals + Greedy
INTUITION: Sort by end. Keep earliest-ending. Count removals.
Time O(n log n), Space O(1)"""
def erase_overlap_intervals(intervals):
    intervals.sort(key=lambda x: x[1])
    count, prev_end = 0, float('-inf')
    for start, end in intervals:
        if start >= prev_end: prev_end = end
        else: count += 1
    return count
if __name__ == "__main__":
    assert erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]]) == 1
    print("✓ All tests passed")
