"""
================================================================
LeetCode #125 — Valid Palindrome (Easy)
Category: Two Pointers
================================================================

PROBLEM:
    A phrase is a palindrome if, after converting to lowercase
    and removing non-alphanumeric characters, it reads the same
    forward and backward.

INTUITION:
    Instead of creating a cleaned copy (extra space), use two
    pointers converging from both ends, skipping non-alphanumeric
    characters in-place. Compare lowercased characters.

APPROACH:
    1. Left pointer at 0, right pointer at end.
    2. Skip non-alnum chars on both sides.
    3. Compare lowercased chars — if mismatch → False.
    4. Move both pointers inward.
    5. If loop completes → True.

COMPLEXITY:
    Time:  O(n) — each character visited at most once per pointer
    Space: O(1) — no extra data structures
================================================================
"""


def is_palindrome(s: str) -> bool:
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("race a car") == False
    assert is_palindrome(" ") == True
    print("✓ All tests passed")
