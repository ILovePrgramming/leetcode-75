"""
LeetCode #39 — Combination Sum (Medium) | Backtracking
INTUITION: At each step, include current candidate (reusable) or move on.
Time O(n^(T/M)), Space O(T/M) where T=target, M=min candidate
"""
def combination_sum(candidates, target):
    res = []
    def backtrack(start, target, path):
        if target == 0:
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > target: break
            path.append(candidates[i])
            backtrack(i, target - candidates[i], path)
            path.pop()
    candidates.sort()
    backtrack(0, target, [])
    return res

if __name__ == "__main__":
    assert sorted(combination_sum([2,3,6,7], 7)) == sorted([[2,2,3],[7]])
    print("✓ All tests passed")
