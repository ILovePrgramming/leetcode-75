"""
================================================================
LeetCode #15 — 3Sum (Medium)
Category: Two Pointers
================================================================

PROBLEM:
    Given an integer array nums, return all unique triplets
    [nums[i], nums[j], nums[k]] such that i ≠ j ≠ k and
    nums[i] + nums[j] + nums[k] == 0.

INTUITION:
    Sort the array. Fix one element and reduce to Two Sum II
    on the remaining sorted subarray. Skip duplicates at every
    level to avoid repeated triplets.

APPROACH:
    1. Sort nums.
    2. For each i, skip if nums[i] == nums[i-1] (avoid dup).
    3. Two pointers: l = i+1, r = end.
    4. If sum < 0 → l++. If sum > 0 → r--.
    5. If sum == 0 → record triplet, skip duplicate l/r values.

COMPLEXITY:
    Time:  O(n²) — outer loop × inner two-pointer scan
    Space: O(1) — ignoring the output list
================================================================
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    res = []

    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        l, r = i + 1, len(nums) - 1
        while l < r:
            total = nums[i] + nums[l] + nums[r]
            if total < 0:
                l += 1
            elif total > 0:
                r -= 1
            else:
                res.append([nums[i], nums[l], nums[r]])
                while l < r and nums[l] == nums[l + 1]:
                    l += 1
                while l < r and nums[r] == nums[r - 1]:
                    r -= 1
                l += 1
                r -= 1

    return res


if __name__ == "__main__":
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 1, 1]) == []
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]
    print("✓ All tests passed")
