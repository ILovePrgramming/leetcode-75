"""
LeetCode #46 — Permutations (Medium) | Backtracking
INTUITION: Choose each unused element at each position.
Time O(n * n!), Space O(n)
"""
def permute(nums):
    res = []
    def backtrack(path, used):
        if len(path) == len(nums):
            res.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]: continue
            used[i] = True
            path.append(nums[i])
            backtrack(path, used)
            path.pop()
            used[i] = False
    backtrack([], [False]*len(nums))
    return res

if __name__ == "__main__":
    assert len(permute([1,2,3])) == 6
    print("✓ All tests passed")
