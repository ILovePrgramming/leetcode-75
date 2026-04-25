"""LeetCode #212 — Word Search II (Hard) | Trie + Backtracking
INTUITION: Build trie from words. DFS from each cell following trie,
    pruning dead branches. Much faster than searching per-word.
Time O(m*n*4^L), Space O(total word chars)"""
def find_words(board, words):
    root = {}
    for w in words:
        node = root
        for c in w: node = node.setdefault(c, {})
        node['#'] = w
    rows, cols = len(board), len(board[0])
    res = []
    def dfs(r, c, node):
        if '#' in node:
            res.append(node.pop('#'))
        if r<0 or c<0 or r>=rows or c>=cols: return
        ch = board[r][c]
        if ch not in node: return
        board[r][c] = '.'
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            dfs(r+dr, c+dc, node[ch])
        board[r][c] = ch
        if not node[ch]: del node[ch]
    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return res
if __name__ == "__main__":
    board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
    result = sorted(find_words(board, ["oath","pea","eat","rain"]))
    assert result == ["eat", "oath"]
    print("✓ All tests passed")
