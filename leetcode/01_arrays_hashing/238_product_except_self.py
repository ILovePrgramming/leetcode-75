"""
================================================================
LeetCode #238 — Product of Array Except Self (Medium)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given an integer array nums, return an array answer such that
    answer[i] = product of all elements except nums[i].
    Must solve without division and in O(n) time.

INTUITION:
    answer[i] = (product of everything LEFT of i) ×
                (product of everything RIGHT of i).
    Compute prefix products in a forward pass, then multiply
    by suffix products in a backward pass.

APPROACH:
    1. Initialize result array with all 1s.
    2. Forward pass: res[i] = running prefix product
       (product of nums[0..i-1]).
    3. Backward pass: multiply res[i] by running suffix
       product (product of nums[i+1..n-1]).
    4. Return result.

COMPLEXITY:
    Time:  O(n) — two passes
    Space: O(1) — excluding the output array
================================================================
"""


def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    res = [1] * n

    # Forward pass: prefix products
    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]

    # Backward pass: multiply by suffix products
    suffix = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]

    return res


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print("✓ All tests passed")
