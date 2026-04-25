"""
================================================================
LeetCode #42 — Trapping Rain Water (Hard)
Category: Two Pointers
================================================================

PROBLEM:
    Given n non-negative integers representing an elevation map,
    compute how much water it can trap after raining.

INTUITION:
    Water at position i = min(maxLeft, maxRight) − height[i].
    Two pointers: always process the side with the smaller known
    max, because water there is determined by that side.

    If height[l] <= height[r], water at l is bounded by left_max.
    We don't need to know the exact right_max — we know it's at
    least height[r] which is >= height[l].

APPROACH:
    1. l=0, r=n-1, left_max=0, right_max=0, water=0.
    2. If height[l] <= height[r]:
       - Update left_max = max(left_max, height[l])
       - water += left_max - height[l]
       - l++
    3. Else:
       - Update right_max = max(right_max, height[r])
       - water += right_max - height[r]
       - r--

COMPLEXITY:
    Time:  O(n) — single pass with two pointers
    Space: O(1)
================================================================
"""


def trap(height: list[int]) -> int:
    l, r = 0, len(height) - 1
    left_max = right_max = water = 0
    while l < r:
        if height[l] <= height[r]:
            left_max = max(left_max, height[l])
            water += left_max - height[l]
            l += 1
        else:
            right_max = max(right_max, height[r])
            water += right_max - height[r]
            r -= 1
    return water


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    print("✓ All tests passed")
