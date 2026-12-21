# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next: return None

        dummy = ListNode()
        dummy.next = head
        cur = dummy
        gap = dummy
        i = 0
        while i <= n:
            gap = gap.next
            i += 1

        while gap:
            cur = cur.next
            gap = gap.next

        cur.next = cur.next.next
        return dummy.next