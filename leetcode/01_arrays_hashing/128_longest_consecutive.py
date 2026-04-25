"""
================================================================
LeetCode #128 — Longest Consecutive Sequence (Medium)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given an unsorted array of integers nums, find the length
    of the longest consecutive elements sequence.
    Must run in O(n) time.

INTUITION:
    Put everything in a set for O(1) lookups. A number n is the
    START of a sequence only if (n-1) is NOT in the set.
    From each start, count how far the sequence extends: n, n+1,
    n+2, ... This is O(n) total because each number is visited
    at most twice (once as a potential start, once during counting).

APPROACH:
    1. Insert all nums into a set.
    2. For each n in set where (n-1) NOT in set (sequence start):
       - Count consecutive: n, n+1, n+2, ... while in set.
    3. Track the maximum count.

COMPLEXITY:
    Time:  O(n) — each element touched at most twice
    Space: O(n) — the set
================================================================
"""


def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)
    best = 0

    for n in num_set:
        # Only start counting from sequence beginnings
        if n - 1 not in num_set:
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)

    return best


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    print("✓ All tests passed")
