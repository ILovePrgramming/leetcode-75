"""LeetCode #22 — Generate Parentheses (Medium) | Stack / Backtracking
INTUITION: Add '(' if open < n, ')' if close < open. Naturally valid.
Time O(4^n/sqrt(n)), Space O(n)"""
def generate_parenthesis(n):
    res = []
    def backtrack(cur, open_c, close_c):
        if len(cur) == 2 * n:
            res.append(cur); return
        if open_c < n: backtrack(cur + '(', open_c + 1, close_c)
        if close_c < open_c: backtrack(cur + ')', open_c, close_c + 1)
    backtrack('', 0, 0)
    return res
if __name__ == "__main__":
    assert sorted(generate_parenthesis(3)) == sorted(["((()))","(()())","(())()","()(())","()()()"])
    print("✓ All tests passed")
