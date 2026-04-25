"""LeetCode #53 — Maximum Subarray / Kadane's (Medium) | Greedy
INTUITION: Extend or restart. If running sum negative, start fresh.
Time O(n), Space O(1)"""
def max_sub_array(nums):
    cur_sum = max_sum = nums[0]
    for n in nums[1:]:
        cur_sum = max(n, cur_sum + n)
        max_sum = max(max_sum, cur_sum)
    return max_sum
if __name__ == "__main__":
    assert max_sub_array([-2,1,-3,4,-1,2,1,-5,4]) == 6
    print("✓ All tests passed")
