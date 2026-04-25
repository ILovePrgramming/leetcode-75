"""LeetCode #19 — Remove Nth Node From End (Medium) | Linked List
INTUITION: Two pointers n apart. When fast hits end, slow is before target.
Time O(n), Space O(1)"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val=val; self.next=next
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n + 1): fast = fast.next
    while fast: slow = slow.next; fast = fast.next
    slow.next = slow.next.next
    return dummy.next
if __name__ == "__main__":
    h = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    h = remove_nth_from_end(h, 2)
    vals = []
    while h: vals.append(h.val); h = h.next
    assert vals == [1,2,3,5]
    print("✓ All tests passed")
