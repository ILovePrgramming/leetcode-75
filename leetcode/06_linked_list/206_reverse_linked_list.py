"""
LeetCode #206 — Reverse Linked List (Easy) | Linked List
INTUITION: Iterate, reversing each pointer. prev=None, curr=head.
    Save next, point curr.next to prev, advance both.
Time O(n), Space O(1)
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next

def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

def to_list(head):
    res = []
    while head: res.append(head.val); head = head.next
    return res

if __name__ == "__main__":
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    assert to_list(reverse_list(head)) == [5,4,3,2,1]
    print("✓ All tests passed")
