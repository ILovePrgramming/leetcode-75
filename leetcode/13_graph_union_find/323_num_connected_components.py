"""
LeetCode #323 — Number of Connected Components (Medium) | Union Find
INTUITION: Start with n components. Each edge merging different roots decreases count by 1.
Time O(E * alpha(n)), Space O(n)
"""
def count_components(n, edges):
    parent = list(range(n))
    rank = [0] * n
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path compression
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb: return 0
        if rank[ra] < rank[rb]: ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]: rank[ra] += 1
        return 1
    components = n
    for a, b in edges:
        components -= union(a, b)
    return components

if __name__ == "__main__":
    assert count_components(5, [[0,1],[1,2],[3,4]]) == 2
    assert count_components(5, [[0,1],[1,2],[2,3],[3,4]]) == 1
    print("✓ All tests passed")
