"""
LeetCode #23 — Merge K Sorted Lists (Hard) | Linked List + Heap
INTUITION: Min-heap of size k. Always pop smallest, push its next.
Time O(n log k), Space O(k)
"""
import heapq
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next

def merge_k_lists(lists):
    heap = []
    for i, l in enumerate(lists):
        if l: heapq.heappush(heap, (l.val, i, l))
    dummy = curr = ListNode()
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next

if __name__ == "__main__":
    lists = [
        ListNode(1, ListNode(4, ListNode(5))),
        ListNode(1, ListNode(3, ListNode(4))),
        ListNode(2, ListNode(6)),
    ]
    res = merge_k_lists(lists)
    vals = []
    while res: vals.append(res.val); res = res.next
    assert vals == [1,1,2,3,4,4,5,6]
    print("✓ All tests passed")
