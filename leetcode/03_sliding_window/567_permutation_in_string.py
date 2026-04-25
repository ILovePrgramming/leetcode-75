"""LeetCode #567 — Permutation in String (Medium) | Sliding Window
INTUITION: Fixed-size window of len(s1) sliding over s2. Compare char counts.
Time O(n), Space O(1)"""
from collections import Counter
def check_inclusion(s1, s2):
    if len(s1) > len(s2): return False
    s1_count = Counter(s1)
    window = Counter(s2[:len(s1)])
    if s1_count == window: return True
    for i in range(len(s1), len(s2)):
        window[s2[i]] += 1
        left = s2[i - len(s1)]
        window[left] -= 1
        if window[left] == 0: del window[left]
        if window == s1_count: return True
    return False
if __name__ == "__main__":
    assert check_inclusion("ab", "eidbaooo") == True
    assert check_inclusion("ab", "eidboaoo") == False
    print("✓ All tests passed")
