"""LeetCode #198 — House Robber (Medium) | DP 1D
INTUITION: dp[i] = max(skip=dp[i-1], rob=dp[i-2]+nums[i]). Time O(n), Space O(1)"""
def rob(nums):
    if len(nums) <= 2: return max(nums) if nums else 0
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    for i in range(2, len(nums)):
        prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
    return prev1
if __name__ == "__main__":
    assert rob([1,2,3,1]) == 4; assert rob([2,7,9,3,1]) == 12
    print("✓ All tests passed")
