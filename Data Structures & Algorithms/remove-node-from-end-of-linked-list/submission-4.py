# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next: return None

        dummy = ListNode(0, head)
        cur = gap = dummy
        # move gap node n + 1 nodes ahead of cur
        for i in range(n + 1):
            gap = gap.next

        # move both until gap falls off the end; cur lands on the node before the nth from last
        while gap:
            cur = cur.next
            gap = gap.next

        # remove nth last
        cur.next = cur.next.next
        return dummy.next