"""
LeetCode #875 — Koko Eating Bananas (Medium) | Binary Search on Answer
INTUITION: Binary search the eating speed k. For given k, compute hours.
    Find smallest k where hours <= h.
Time O(n log m), Space O(1)
"""
import math
def min_eating_speed(piles, h):
    l, r = 1, max(piles)
    while l < r:
        mid = (l + r) // 2
        hours = sum(math.ceil(p / mid) for p in piles)
        if hours <= h: r = mid
        else: l = mid + 1
    return l

if __name__ == "__main__":
    assert min_eating_speed([3,6,7,11], 8) == 4
    assert min_eating_speed([30,11,23,4,20], 5) == 30
    print("✓ All tests passed")
