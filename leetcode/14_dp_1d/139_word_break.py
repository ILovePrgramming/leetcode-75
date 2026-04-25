"""LeetCode #139 — Word Break (Medium) | DP 1D
INTUITION: dp[i] = True if s[0:i] segmentable. Check each word ending at i.
Time O(n^2 * m), Space O(n)"""
def word_break(s, word_dict):
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for w in word_dict:
            if i >= len(w) and dp[i-len(w)] and s[i-len(w):i] == w:
                dp[i] = True; break
    return dp[len(s)]
if __name__ == "__main__":
    assert word_break("leetcode", ["leet","code"]) == True
    assert word_break("catsandog", ["cats","dog","sand","and","cat"]) == False
    print("✓ All tests passed")
