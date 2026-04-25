"""
LeetCode #133 — Clone Graph (Medium) | Graph DFS
INTUITION: HashMap old→clone. DFS: if visited return clone, else create and recurse.
Time O(V+E), Space O(V)
"""
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val; self.neighbors = neighbors if neighbors else []

def clone_graph(node):
    if not node: return None
    old_to_new = {}
    def dfs(n):
        if n in old_to_new: return old_to_new[n]
        clone = Node(n.val)
        old_to_new[n] = clone
        for nei in n.neighbors:
            clone.neighbors.append(dfs(nei))
        return clone
    return dfs(node)

if __name__ == "__main__":
    n1, n2, n3 = Node(1), Node(2), Node(3)
    n1.neighbors = [n2, n3]; n2.neighbors = [n1]; n3.neighbors = [n1]
    c = clone_graph(n1)
    assert c.val == 1 and len(c.neighbors) == 2
    assert c is not n1  # different object
    print("✓ All tests passed")
