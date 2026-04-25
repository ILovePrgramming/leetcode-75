"""
================================================================
LeetCode #76 — Minimum Window Substring (Hard)
Category: Sliding Window
================================================================

PROBLEM:
    Given strings s and t, return the minimum window substring
    of s containing every character of t (including duplicates).

INTUITION:
    Classic shrinkable sliding window. Expand right until all
    of t is covered, then shrink left to minimize, tracking best.

APPROACH:
    1. Count target chars (need). Track have vs total.
    2. Expand right: update window counts. When a char reaches
       its needed count, increment have.
    3. While have == total: update best, shrink left.
    4. Return best window.

COMPLEXITY:
    Time:  O(|s| + |t|)    Space: O(|s| + |t|)
================================================================
"""
from collections import Counter

def min_window(s, t):
    if not t: return ""
    need = Counter(t)
    window = {}
    have, total = 0, len(need)
    res, res_len = [-1, -1], float('inf')
    l = 0
    for r in range(len(s)):
        c = s[r]
        window[c] = window.get(c, 0) + 1
        if c in need and window[c] == need[c]:
            have += 1
        while have == total:
            if (r - l + 1) < res_len:
                res, res_len = [l, r], r - l + 1
            window[s[l]] -= 1
            if s[l] in need and window[s[l]] < need[s[l]]:
                have -= 1
            l += 1
    l, r = res
    return s[l:r+1] if res_len != float('inf') else ""

if __name__ == "__main__":
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"
    assert min_window("a", "aa") == ""
    print("✓ All tests passed")
