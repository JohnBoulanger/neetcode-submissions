"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

from collections import defaultdict

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return None

        created = defaultdict()

        newHead = Node(head.val)
        created[head] = newHead
        created[None] = None
        newCur = newHead
        cur = head
        while cur:
            if cur.next not in created:
                created[cur.next] = Node(cur.next.val)
            newCur.next = created[cur.next]
            if cur.random not in created:
                created[cur.random] = Node(cur.random.val)
            newCur.random = created[cur.random]
            cur = cur.next
            newCur = newCur.next

        return newHead
