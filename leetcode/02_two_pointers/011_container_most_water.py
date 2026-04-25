"""
================================================================
LeetCode #11 — Container With Most Water (Medium)
Category: Two Pointers
================================================================

PROBLEM:
    Given n non-negative integers representing heights of vertical
    lines, find two lines that form a container holding the most water.

INTUITION:
    Start with the widest container (pointers at both ends). Area is
    limited by the shorter line. Moving the shorter pointer inward
    might find a taller line — moving the taller one can only reduce
    width without helping height.

APPROACH:
    1. l=0, r=n-1, track best area.
    2. area = min(h[l], h[r]) × (r-l).
    3. Move the pointer with the shorter height.
    4. Return best.

COMPLEXITY:
    Time:  O(n) — each pointer moves inward at most n times total
    Space: O(1)
================================================================
"""


def max_area(height: list[int]) -> int:
    l, r = 0, len(height) - 1
    best = 0
    while l < r:
        area = min(height[l], height[r]) * (r - l)
        best = max(best, area)
        if height[l] < height[r]:
            l += 1
        else:
            r -= 1
    return best


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    print("✓ All tests passed")
