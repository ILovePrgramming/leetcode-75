"""LeetCode #62 — Unique Paths (Medium) | DP 2D
INTUITION: dp[r][c] = dp[r-1][c] + dp[r][c-1]. Optimize to 1D row.
Time O(m*n), Space O(n)"""
def unique_paths(m, n):
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n): dp[j] += dp[j-1]
    return dp[-1]
if __name__ == "__main__":
    assert unique_paths(3, 7) == 28; assert unique_paths(3, 2) == 3
    print("✓ All tests passed")
