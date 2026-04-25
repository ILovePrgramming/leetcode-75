"""LeetCode #70 — Climbing Stairs (Easy) | DP 1D
INTUITION: Fibonacci. ways(n) = ways(n-1) + ways(n-2). Time O(n), Space O(1)"""
def climb_stairs(n):
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(3, n + 1): a, b = b, a + b
    return b
if __name__ == "__main__":
    assert climb_stairs(3) == 3; assert climb_stairs(5) == 8
    print("✓ All tests passed")
