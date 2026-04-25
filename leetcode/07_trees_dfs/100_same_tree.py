"""LeetCode #100 — Same Tree (Easy) | DFS
INTUITION: Both None=True, one None=False, vals differ=False, recurse both subtrees.
Time O(n), Space O(h)"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right
def is_same_tree(p, q):
    if not p and not q: return True
    if not p or not q: return False
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
if __name__ == "__main__":
    a = TreeNode(1, TreeNode(2), TreeNode(3))
    b = TreeNode(1, TreeNode(2), TreeNode(3))
    assert is_same_tree(a, b) == True
    print("✓ All tests passed")
