"""LeetCode #268 — Missing Number (Easy) | Bit Manipulation / Math
INTUITION: expected_sum - actual_sum = missing. Or XOR all. Time O(n), Space O(1)"""
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)
if __name__ == "__main__":
    assert missing_number([3,0,1]) == 2; assert missing_number([9,6,4,2,3,5,7,0,1]) == 8
    print("✓ All tests passed")
