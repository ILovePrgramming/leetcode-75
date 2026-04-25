"""LeetCode #300 — Longest Increasing Subsequence (Medium) | DP / Binary Search
INTUITION: Patience sorting. Maintain tails array. Binary search for position.
Time O(n log n), Space O(n)"""
import bisect
def length_of_lis(nums):
    tails = []
    for n in nums:
        pos = bisect.bisect_left(tails, n)
        if pos == len(tails): tails.append(n)
        else: tails[pos] = n
    return len(tails)
if __name__ == "__main__":
    assert length_of_lis([10,9,2,5,3,7,101,18]) == 4
    print("✓ All tests passed")
