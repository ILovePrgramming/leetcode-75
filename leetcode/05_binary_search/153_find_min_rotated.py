"""
LeetCode #153 — Find Minimum in Rotated Sorted Array (Medium) | Binary Search
INTUITION: If nums[mid] > nums[r], min is in right half. Else left half.
Time O(log n), Space O(1)
"""
def find_min(nums):
    l, r = 0, len(nums) - 1
    while l < r:
        mid = (l + r) // 2
        if nums[mid] > nums[r]: l = mid + 1
        else: r = mid
    return nums[l]

if __name__ == "__main__":
    assert find_min([3,4,5,1,2]) == 1
    assert find_min([4,5,6,7,0,1,2]) == 0
    print("✓ All tests passed")
