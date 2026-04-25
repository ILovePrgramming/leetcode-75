"""
LeetCode #226 — Invert Binary Tree (Easy) | Trees — DFS
INTUITION: Swap left/right at every node recursively.
Time O(n), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def invert_tree(root):
    if not root: return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root

if __name__ == "__main__":
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7, TreeNode(6), TreeNode(9)))
    inv = invert_tree(root)
    assert inv.left.val == 7 and inv.right.val == 2
    print("✓ All tests passed")
