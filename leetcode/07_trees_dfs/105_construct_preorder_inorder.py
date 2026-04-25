"""LeetCode #105 — Construct Binary Tree from Preorder and Inorder (Medium) | DFS
INTUITION: preorder[0]=root. Find in inorder → left subtree is left of it, right is right.
Time O(n), Space O(n)"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right
def build_tree(preorder, inorder):
    if not preorder: return None
    root = TreeNode(preorder[0])
    mid = inorder.index(preorder[0])
    root.left = build_tree(preorder[1:mid+1], inorder[:mid])
    root.right = build_tree(preorder[mid+1:], inorder[mid+1:])
    return root
if __name__ == "__main__":
    tree = build_tree([3,9,20,15,7], [9,3,15,20,7])
    assert tree.val == 3 and tree.left.val == 9 and tree.right.val == 20
    print("✓ All tests passed")
