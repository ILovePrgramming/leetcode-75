"""
LeetCode #79 — Word Search (Medium) | Backtracking
INTUITION: DFS from each matching cell. Mark visited, recurse 4 dirs, unmark.
Time O(m*n*4^L), Space O(L)
"""
def exist(board, word):
    rows, cols = len(board), len(board[0])
    def dfs(r, c, i):
        if i == len(word): return True
        if r<0 or c<0 or r>=rows or c>=cols: return False
        if board[r][c] != word[i]: return False
        tmp, board[r][c] = board[r][c], '#'
        found = (dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or
                 dfs(r,c+1,i+1) or dfs(r,c-1,i+1))
        board[r][c] = tmp
        return found
    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0): return True
    return False

if __name__ == "__main__":
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    assert exist(board, "ABCCED") == True
    assert exist(board, "SEE") == True
    print("✓ All tests passed")
