"""
LeetCode #78 — Subsets (Medium) | Backtracking
INTUITION: Include/exclude each element. Every node in recursion tree = valid subset.
Time O(n * 2^n), Space O(n)
"""
def subsets(nums):
    res = []
    def backtrack(start, path):
        res.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return res

if __name__ == "__main__":
    result = subsets([1,2,3])
    assert len(result) == 8  # 2^3
    print("✓ All tests passed")
