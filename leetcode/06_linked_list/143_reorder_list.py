"""LeetCode #143 — Reorder List (Medium) | Linked List
INTUITION: Find middle, reverse 2nd half, interleave merge.
Time O(n), Space O(1)"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val=val; self.next=next
def reorder_list(head):
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next; fast = fast.next.next
    prev, curr = None, slow.next
    slow.next = None
    while curr:
        nxt = curr.next; curr.next = prev; prev = curr; curr = nxt
    first, second = head, prev
    while second:
        t1, t2 = first.next, second.next
        first.next = second; second.next = t1
        first, second = t1, t2
if __name__ == "__main__":
    h = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    reorder_list(h)
    vals = []
    while h: vals.append(h.val); h = h.next
    assert vals == [1,4,2,3]
    print("✓ All tests passed")
