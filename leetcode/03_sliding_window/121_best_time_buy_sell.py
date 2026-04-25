"""
================================================================
LeetCode #121 — Best Time to Buy and Sell Stock (Easy)
Category: Sliding Window
================================================================

PROBLEM:
    Given prices[i] = stock price on day i, maximize profit
    from one buy and one sell (must buy before sell).

INTUITION:
    Track the minimum price seen so far. At each day, the best
    profit if selling today = price − min_so_far. This is a
    sliding window where the left boundary is the cheapest day.

APPROACH:
    1. min_price = infinity, max_profit = 0.
    2. For each price p:
       - min_price = min(min_price, p)
       - max_profit = max(max_profit, p − min_price)
    3. Return max_profit.

COMPLEXITY:
    Time:  O(n)    Space: O(1)
================================================================
"""

def max_profit(prices):
    min_price = float('inf')
    max_prof = 0
    for p in prices:
        min_price = min(min_price, p)
        max_prof = max(max_prof, p - min_price)
    return max_prof

if __name__ == "__main__":
    assert max_profit([7,1,5,3,6,4]) == 5
    assert max_profit([7,6,4,3,1]) == 0
    print("✓ All tests passed")
