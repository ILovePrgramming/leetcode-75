"""LeetCode #73 — Set Matrix Zeroes (Medium) | Matrix
INTUITION: Use first row/col as markers. Mark, apply, handle first row/col last.
Time O(m*n), Space O(1)"""
def set_zeroes(matrix):
    m, n = len(matrix), len(matrix[0])
    first_row = any(matrix[0][j] == 0 for j in range(n))
    first_col = any(matrix[i][0] == 0 for i in range(m))
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    if first_row:
        for j in range(n): matrix[0][j] = 0
    if first_col:
        for i in range(m): matrix[i][0] = 0
if __name__ == "__main__":
    m = [[1,1,1],[1,0,1],[1,1,1]]
    set_zeroes(m)
    assert m == [[1,0,1],[0,0,0],[1,0,1]]
    print("✓ All tests passed")
