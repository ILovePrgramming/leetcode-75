"""LeetCode #5 — Longest Palindromic Substring (Medium) | DP / Expand Around Center
INTUITION: For each index, expand outward (odd and even centers) while chars match.
Time O(n^2), Space O(1)"""
def longest_palindrome(s):
    res = ""
    for i in range(len(s)):
        for l, r in [(i, i), (i, i + 1)]:
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > len(res):
                    res = s[l:r+1]
                l -= 1
                r += 1
    return res
if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    print("✓ All tests passed")
