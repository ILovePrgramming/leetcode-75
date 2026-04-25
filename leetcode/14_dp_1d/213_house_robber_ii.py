"""LeetCode #213 — House Robber II (Medium) | DP 1D
INTUITION: Houses in circle. Can't rob first AND last.
    Run House Robber twice: exclude last, exclude first. Take max.
Time O(n), Space O(1)"""
def rob(nums):
    if len(nums) == 1: return nums[0]
    def helper(arr):
        prev2 = prev1 = 0
        for n in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + n)
        return prev1
    return max(helper(nums[:-1]), helper(nums[1:]))
if __name__ == "__main__":
    assert rob([2,3,2]) == 3
    assert rob([1,2,3,1]) == 4
    assert rob([1,2,3]) == 3
    print("✓ All tests passed")
