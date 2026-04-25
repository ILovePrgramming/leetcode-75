"""
================================================================
LeetCode #49 — Group Anagrams (Medium)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given an array of strings strs, group the anagrams together.
    You can return the answer in any order.

INTUITION:
    All anagrams produce the same string when their characters
    are sorted. Use that sorted form as a hash key to bucket
    them together. E.g., "eat", "tea", "ate" all become "aet".

APPROACH:
    1. Create a defaultdict(list).
    2. For each string, sort its characters to form a canonical key.
    3. Append the original string to that key's bucket.
    4. Return all bucket lists.

COMPLEXITY:
    Time:  O(n · k log k) where n = number of strings, k = max length
    Space: O(n · k) — storing all strings in hash map
================================================================
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    # Sort inner lists and outer list for comparison
    result = sorted([sorted(g) for g in result])
    expected = sorted([sorted(g) for g in [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]])
    assert result == expected
    print("✓ All tests passed")
