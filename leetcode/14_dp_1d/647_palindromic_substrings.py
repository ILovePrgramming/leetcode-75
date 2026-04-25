"""LeetCode #647 — Palindromic Substrings (Medium) | DP / Expand Around Center
INTUITION: Same expand-around-center. Count every valid expansion.
Time O(n^2), Space O(1)"""
def count_substrings(s):
    count = 0
    for i in range(len(s)):
        for l, r in [(i, i), (i, i + 1)]:
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
    return count
if __name__ == "__main__":
    assert count_substrings("abc") == 3
    assert count_substrings("aaa") == 6
    print("✓ All tests passed")
