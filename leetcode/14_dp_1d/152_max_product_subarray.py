"""LeetCode #152 — Maximum Product Subarray (Medium) | DP 1D
INTUITION: Negatives flip max↔min. Track both cur_max and cur_min.
Time O(n), Space O(1)"""
def max_product(nums):
    cur_max = cur_min = result = nums[0]
    for n in nums[1:]:
        candidates = (n, n * cur_max, n * cur_min)
        cur_max, cur_min = max(candidates), min(candidates)
        result = max(result, cur_max)
    return result
if __name__ == "__main__":
    assert max_product([2,3,-2,4]) == 6
    assert max_product([-2,0,-1]) == 0
    assert max_product([-2,3,-4]) == 24
    print("✓ All tests passed")
