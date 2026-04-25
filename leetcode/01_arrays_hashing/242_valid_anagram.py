"""
================================================================
LeetCode #242 — Valid Anagram (Easy)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given two strings s and t, return True if t is an anagram of s.
    An anagram uses the exact same characters the exact same
    number of times.

INTUITION:
    Two strings are anagrams iff they have identical character
    frequency distributions. Python's Counter makes this trivial.
    Alternative: sort both and compare — O(n log n) but O(1) space.

APPROACH:
    1. Count character frequencies of s and t using Counter.
    2. Return True if both counters are equal.

COMPLEXITY:
    Time:  O(n) where n = len(s) + len(t)
    Space: O(1) — at most 26 lowercase letters
================================================================
"""

from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    assert is_anagram("", "") == True
    print("✓ All tests passed")
