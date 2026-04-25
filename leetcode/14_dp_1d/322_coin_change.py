"""LeetCode #322 — Coin Change (Medium) | DP 1D
INTUITION: dp[a] = min coins for amount a. Try each coin. Time O(amount*n), Space O(amount)"""
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if a - c >= 0: dp[a] = min(dp[a], dp[a-c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
if __name__ == "__main__":
    assert coin_change([1,2,5], 11) == 3; assert coin_change([2], 3) == -1
    print("✓ All tests passed")
