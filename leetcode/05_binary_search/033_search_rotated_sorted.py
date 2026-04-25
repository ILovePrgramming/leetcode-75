"""
LeetCode #33 — Search in Rotated Sorted Array (Medium) | Binary Search
PROBLEM: Search target in rotated sorted array.
INTUITION: One half around mid is always sorted. Check if target is in
    the sorted half; if yes, search there, else search the other half.
Time O(log n), Space O(1)
"""
def search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        mid = (l + r) // 2
        if nums[mid] == target: return mid
        if nums[l] <= nums[mid]:  # left half sorted
            if nums[l] <= target < nums[mid]: r = mid - 1
            else: l = mid + 1
        else:  # right half sorted
            if nums[mid] < target <= nums[r]: l = mid + 1
            else: r = mid - 1
    return -1

if __name__ == "__main__":
    assert search([4,5,6,7,0,1,2], 0) == 4
    assert search([4,5,6,7,0,1,2], 3) == -1
    print("✓ All tests passed")
