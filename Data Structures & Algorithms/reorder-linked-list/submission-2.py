# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        # slow represents midpoint
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # reverse everything after slow
        cur = slow.next
        slow.next = None
        prev = None
        while cur:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt

        # prev now holds head of reversed list, weave them together
        cur1, cur2 = head, prev
        while cur1 and cur2:
            next1 = cur1.next
            next2 = cur2.next
            cur1.next = cur2
            cur2.next = next1
            cur1 = next1
            cur2 = next2
        return 

        