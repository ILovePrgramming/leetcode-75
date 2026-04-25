"""
LeetCode #230 — Kth Smallest Element in BST (Medium) | DFS In-order
INTUITION: In-order traversal visits BST nodes in ascending order.
    kth node visited = answer. Use iterative stack.
Time O(h + k), Space O(h)
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val; self.left=left; self.right=right

def kth_smallest(root, k):
    stack = []
    curr = root
    while stack or curr:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0: return curr.val
        curr = curr.right

if __name__ == "__main__":
    root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    assert kth_smallest(root, 1) == 1
    assert kth_smallest(root, 3) == 3
    print("✓ All tests passed")
