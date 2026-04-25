"""LeetCode #55 — Jump Game (Medium) | Greedy
INTUITION: Track farthest reachable. If i > farthest, stuck.
Time O(n), Space O(1)"""
def can_jump(nums):
    farthest = 0
    for i in range(len(nums)):
        if i > farthest: return False
        farthest = max(farthest, i + nums[i])
    return True
if __name__ == "__main__":
    assert can_jump([2,3,1,1,4]) == True; assert can_jump([3,2,1,0,4]) == False
    print("✓ All tests passed")
