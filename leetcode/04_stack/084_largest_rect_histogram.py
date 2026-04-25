"""
================================================================
LeetCode #84 — Largest Rectangle in Histogram (Hard)
Category: Stack (Monotonic)
================================================================
PROBLEM: Find largest rectangle area in histogram bars.
INTUITION: Monotonic increasing stack. When a shorter bar arrives,
    pop taller bars and compute their max rectangle area.
    The popped bar's rectangle extends from its start index to
    current position.
COMPLEXITY: Time O(n), Space O(n)
================================================================
"""
def largest_rectangle_area(heights):
    stack = []  # (start_index, height)
    max_area = 0
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            max_area = max(max_area, height * (i - idx))
            start = idx
        stack.append((start, h))
    for idx, height in stack:
        max_area = max(max_area, height * (len(heights) - idx))
    return max_area

if __name__ == "__main__":
    assert largest_rectangle_area([2,1,5,6,2,3]) == 10
    assert largest_rectangle_area([2,4]) == 4
    print("✓ All tests passed")
