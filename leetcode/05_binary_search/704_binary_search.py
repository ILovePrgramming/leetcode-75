"""
LeetCode #704 — Binary Search (Easy) | Category: Binary Search
PROBLEM: Search sorted array for target. Return index or -1.
INTUITION: Halve search space each step by comparing with mid.
Time O(log n), Space O(1)
"""
def search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        mid = (l + r) // 2
        if nums[mid] == target: return mid
        elif nums[mid] < target: l = mid + 1
        else: r = mid - 1
    return -1

if __name__ == "__main__":
    assert search([-1,0,3,5,9,12], 9) == 4
    assert search([-1,0,3,5,9,12], 2) == -1
    print("✓ All tests passed")
