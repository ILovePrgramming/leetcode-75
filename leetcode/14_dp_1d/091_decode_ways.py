"""LeetCode #91 — Decode Ways (Medium) | DP 1D
INTUITION: At each position, take 1 digit (if valid) or 2 digits (if 10-26).
    dp[i] = dp[i-1] (single) + dp[i-2] (pair).
Time O(n), Space O(n)"""
def num_decodings(s):
    if not s or s[0] == '0': return 0
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1
    for i in range(2, n + 1):
        if s[i-1] != '0':
            dp[i] += dp[i-1]
        two = int(s[i-2:i])
        if 10 <= two <= 26:
            dp[i] += dp[i-2]
    return dp[n]
if __name__ == "__main__":
    assert num_decodings("12") == 2
    assert num_decodings("226") == 3
    assert num_decodings("06") == 0
    print("✓ All tests passed")
