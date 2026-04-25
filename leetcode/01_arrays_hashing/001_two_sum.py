"""
================================================================
LeetCode #1 — Two Sum (Easy)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given an array of integers `nums` and an integer `target`,
    return the indices of the two numbers that add up to target.
    You may assume each input has exactly one solution, and you
    may not use the same element twice.

INTUITION:
    Brute force checks every pair → O(n²). We can do better by
    asking: "Have I already seen the complement (target − current)?"
    A hash map answers that lookup in O(1).

    As we scan left to right, we store each number's index in a dict.
    For every new number, we check if its complement already exists
    in the dict. If yes, we've found our pair.

APPROACH:
    1. Create an empty dictionary `seen`.
    2. Iterate through nums with index i.
    3. Compute complement = target − nums[i].
    4. If complement is in seen → return [seen[complement], i].
    5. Otherwise store seen[nums[i]] = i.

COMPLEXITY:
    Time:  O(n) — single pass through array
    Space: O(n) — hash map stores up to n entries
================================================================
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, n in enumerate(nums):
        comp = target - n
        if comp in seen:
            return [seen[comp], i]
        seen[n] = i


# ---- Tests ----
if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("✓ All tests passed")
