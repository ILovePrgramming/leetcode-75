"""
================================================================
LeetCode #3 — Longest Substring Without Repeating Characters (Medium)
Category: Sliding Window
================================================================

PROBLEM:
    Given a string s, find the length of the longest substring
    without repeating characters.

INTUITION:
    Maintain a sliding window [l, r] containing no duplicates.
    Expand right. When a duplicate is found, shrink from the left
    until valid again. A set tracks current window characters.

APPROACH:
    1. Set for current window chars. l = 0, best = 0.
    2. For each r:
       - While s[r] in set: remove s[l], l += 1.
       - Add s[r] to set.
       - best = max(best, r - l + 1).
    3. Return best.

COMPLEXITY:
    Time:  O(n) — each char added/removed at most once
    Space: O(min(n, alphabet_size))
================================================================
"""

def length_of_longest_substring(s):
    char_set = set()
    l = best = 0
    for r in range(len(s)):
        while s[r] in char_set:
            char_set.remove(s[l])
            l += 1
        char_set.add(s[r])
        best = max(best, r - l + 1)
    return best

if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    print("✓ All tests passed")
