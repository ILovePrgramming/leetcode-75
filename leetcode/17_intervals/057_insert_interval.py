"""LeetCode #57 — Insert Interval (Medium) | Intervals
INTUITION: Three phases: intervals before overlap, merge overlapping, intervals after.
Time O(n), Space O(n)"""
def insert(intervals, new_interval):
    res = []
    for i, intv in enumerate(intervals):
        if intv[1] < new_interval[0]:
            res.append(intv)
        elif intv[0] > new_interval[1]:
            res.append(new_interval)
            return res + intervals[i:]
        else:
            new_interval = [min(new_interval[0], intv[0]), max(new_interval[1], intv[1])]
    res.append(new_interval)
    return res
if __name__ == "__main__":
    assert insert([[1,3],[6,9]], [2,5]) == [[1,5],[6,9]]
    assert insert([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8]) == [[1,2],[3,10],[12,16]]
    print("✓ All tests passed")
