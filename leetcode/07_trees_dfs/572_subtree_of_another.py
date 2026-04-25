"""LeetCode #572 — Subtree of Another Tree (Easy) | DFS
INTUITION: For each node, check if subtree rooted there = subRoot (via Same Tree).
Time O(m*n), Space O(h)"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right
def is_subtree(root, sub_root):
    if not root: return False
    if _same(root, sub_root): return True
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)
def _same(p, q):
    if not p and not q: return True
    if not p or not q: return False
    return p.val == q.val and _same(p.left, q.left) and _same(p.right, q.right)
if __name__ == "__main__":
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub = TreeNode(4, TreeNode(1), TreeNode(2))
    assert is_subtree(root, sub) == True
    print("✓ All tests passed")
