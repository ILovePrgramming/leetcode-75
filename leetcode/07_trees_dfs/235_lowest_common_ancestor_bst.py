"""LeetCode #235 — Lowest Common Ancestor of BST (Medium) | DFS
INTUITION: Both < root → go left. Both > root → go right. Else root = LCA.
Time O(h), Space O(1)"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right
def lowest_common_ancestor(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val: root = root.left
        elif p.val > root.val and q.val > root.val: root = root.right
        else: return root
if __name__ == "__main__":
    root = TreeNode(6, TreeNode(2, TreeNode(0), TreeNode(4)), TreeNode(8))
    p, q = root.left, root.right
    assert lowest_common_ancestor(root, p, q).val == 6
    print("✓ All tests passed")
