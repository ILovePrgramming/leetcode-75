"""
================================================================
LeetCode #347 — Top K Frequent Elements (Medium)
Category: Arrays & Hashing
================================================================

PROBLEM:
    Given an integer array nums and an integer k, return the k
    most frequent elements. Answer may be in any order.

INTUITION:
    A heap gives O(n log k). But bucket sort achieves O(n):
    create an array of buckets indexed by frequency (max
    frequency = n). Sweep from highest bucket downward.

APPROACH:
    1. Count frequencies with a dict.
    2. Create buckets[0..n] where buckets[f] = list of nums
       with frequency f.
    3. Iterate from highest bucket down, collecting elements
       until you have k items.

COMPLEXITY:
    Time:  O(n) — counting + bucket sweep
    Space: O(n) — buckets array
================================================================
"""


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    count = {}
    freq = [[] for _ in range(len(nums) + 1)]

    for n in nums:
        count[n] = count.get(n, 0) + 1

    for n, c in count.items():
        freq[c].append(n)

    res = []
    for i in range(len(freq) - 1, 0, -1):
        for n in freq[i]:
            res.append(n)
            if len(res) == k:
                return res


if __name__ == "__main__":
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    print("✓ All tests passed")
