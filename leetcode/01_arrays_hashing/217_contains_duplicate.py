"""
================================================================
LeetCode #217 — Contains Duplicate (Easy)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given an integer array nums, return True if any value appears
    at least twice, False if every element is distinct.

INTUITION:
    Sorting then checking neighbors works in O(n log n). But a
    set gives O(n): for each element, check if it's already in
    the set before adding. The first duplicate triggers an early
    return.

APPROACH:
    1. Create an empty set `seen`.
    2. For each number n in nums:
       - If n is in seen → return True (duplicate found).
       - Otherwise add n to seen.
    3. If the loop finishes → return False (all unique).

COMPLEXITY:
    Time:  O(n) — single pass, O(1) set lookups
    Space: O(n) — set stores up to n elements
================================================================
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) == True
    assert contains_duplicate([1, 2, 3, 4]) == False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) == True
    print("✓ All tests passed")
