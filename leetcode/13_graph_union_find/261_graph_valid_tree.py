"""LeetCode #261 — Graph Valid Tree (Medium) | Union Find
INTUITION: A tree has exactly n-1 edges and no cycles. If union finds same root → cycle.
Time O(E * alpha(n)), Space O(n)"""
def valid_tree(n, edges):
    if len(edges) != n - 1: return False
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb: return False
        parent[ra] = rb
        return True
    return all(union(a, b) for a, b in edges)
if __name__ == "__main__":
    assert valid_tree(5, [[0,1],[0,2],[0,3],[1,4]]) == True
    assert valid_tree(5, [[0,1],[1,2],[2,3],[1,3],[1,4]]) == False
    print("✓ All tests passed")
