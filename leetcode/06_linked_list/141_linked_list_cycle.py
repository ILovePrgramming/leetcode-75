"""
LeetCode #141 — Linked List Cycle (Easy) | Linked List
INTUITION: Floyd's tortoise and hare. Slow=1 step, fast=2 steps.
    If cycle exists, they meet. If fast reaches null, no cycle.
Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

if __name__ == "__main__":
    # Create cycle: 3 -> 2 -> 0 -> -4 -> back to 2
    n1, n2, n3, n4 = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
    n1.next = n2; n2.next = n3; n3.next = n4; n4.next = n2
    assert has_cycle(n1) == True
    assert has_cycle(ListNode(1)) == False
    print("✓ All tests passed")
