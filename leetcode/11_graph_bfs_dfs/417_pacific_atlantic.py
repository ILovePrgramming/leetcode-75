"""
LeetCode #417 — Pacific Atlantic Water Flow (Medium) | Graph DFS
INTUITION: Reverse: DFS uphill from ocean borders. Return intersection.
Time O(m*n), Space O(m*n)
"""
def pacific_atlantic(heights):
    if not heights: return []
    rows, cols = len(heights), len(heights[0])
    pac, atl = set(), set()
    def dfs(r, c, visit, prev_h):
        if (r,c) in visit or r<0 or c<0 or r>=rows or c>=cols: return
        if heights[r][c] < prev_h: return
        visit.add((r,c))
        for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            dfs(r+dr, c+dc, visit, heights[r][c])
    for c in range(cols):
        dfs(0, c, pac, 0); dfs(rows-1, c, atl, 0)
    for r in range(rows):
        dfs(r, 0, pac, 0); dfs(r, cols-1, atl, 0)
    return list(pac & atl)

if __name__ == "__main__":
    h = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
    assert len(pacific_atlantic(h)) == 7
    print("✓ All tests passed")
