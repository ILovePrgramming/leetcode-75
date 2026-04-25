"""LeetCode #56 — Merge Intervals (Medium) | Intervals
INTUITION: Sort by start. If overlap, extend end. Else new interval.
Time O(n log n), Space O(n)"""
def merge(intervals):
    intervals.sort()
    res = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= res[-1][1]: res[-1][1] = max(res[-1][1], end)
        else: res.append([start, end])
    return res
if __name__ == "__main__":
    assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    print("✓ All tests passed")
