"""
================================================================
LeetCode #424 — Longest Repeating Character Replacement (Medium)
Category: Sliding Window
================================================================

PROBLEM:
    Given string s and int k, change at most k characters.
    Find the longest substring containing one repeating letter.

INTUITION:
    In a window of size W, chars to replace = W − count_of_most_frequent.
    If that exceeds k, the window is invalid — shrink from left.
    Key insight: maxFreq never needs to decrease. Even if it's
    "stale" for the current window, it only matters that we find
    a LONGER valid window, which requires a HIGHER maxFreq.

APPROACH:
    1. Track char counts in window. Track maxFreq.
    2. If window_size − maxFreq > k → shrink left.
    3. Update best = r − l + 1.

COMPLEXITY:
    Time:  O(n)    Space: O(1) — 26 letters max
================================================================
"""

def character_replacement(s, k):
    count = {}
    l = max_freq = best = 0
    for r in range(len(s)):
        count[s[r]] = count.get(s[r], 0) + 1
        max_freq = max(max_freq, count[s[r]])
        if (r - l + 1) - max_freq > k:
            count[s[l]] -= 1
            l += 1
        best = max(best, r - l + 1)
    return best

if __name__ == "__main__":
    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4
    print("✓ All tests passed")
