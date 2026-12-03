"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque, defaultdict

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None

        def bfs(node, clone):
            q = deque([(node, clone)])
            visited[node] = clone
            while q:
                node, clone = q.popleft()
                for n in node.neighbors:
                    # create new node, add it to list of neighbors
                    if n not in visited:
                        clone.neighbors.append(Node(n.val))
                        q.append((n, clone.neighbors[-1]))
                        visited[n] = clone.neighbors[-1]
                    # already built node, add the one we created to neighbors
                    else:
                        clone.neighbors.append(visited[n])

        # dict of nodes already created
        visited = defaultdict(Node)
        clone = Node(node.val)
        bfs(node, clone)

        return clone