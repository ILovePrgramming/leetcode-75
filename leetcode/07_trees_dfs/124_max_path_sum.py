"""
LeetCode #124 — Binary Tree Maximum Path Sum (Hard) | DFS
INTUITION: At each node, max path through it = val + max(0, left) + max(0, right).
    Return val + max(left, right) upward (one branch only).
Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def max_path_sum(root):
    res = [float('-inf')]
    def dfs(node):
        if not node: return 0
        left = max(0, dfs(node.left))
        right = max(0, dfs(node.right))
        res[0] = max(res[0], node.val + left + right)
        return node.val + max(left, right)
    dfs(root)
    return res[0]

if __name__ == "__main__":
    root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert max_path_sum(root) == 42
    print("✓ All tests passed")
