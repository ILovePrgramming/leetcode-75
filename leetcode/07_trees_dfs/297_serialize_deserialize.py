"""LeetCode #297 — Serialize and Deserialize Binary Tree (Hard) | DFS
INTUITION: Preorder with 'N' for nulls uniquely defines tree. Deserialize with iterator.
Time O(n), Space O(n)"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right
class Codec:
    def serialize(self, root):
        res = []
        def dfs(node):
            if not node: res.append('N'); return
            res.append(str(node.val))
            dfs(node.left); dfs(node.right)
        dfs(root)
        return ','.join(res)
    def deserialize(self, data):
        vals = iter(data.split(','))
        def dfs():
            val = next(vals)
            if val == 'N': return None
            node = TreeNode(int(val))
            node.left = dfs(); node.right = dfs()
            return node
        return dfs()
if __name__ == "__main__":
    c = Codec()
    root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    s = c.serialize(root)
    d = c.deserialize(s)
    assert d.val == 1 and d.left.val == 2 and d.right.right.val == 5
    print("✓ All tests passed")
