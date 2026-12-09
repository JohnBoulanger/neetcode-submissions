from collections import defaultdict, deque

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # list of neighbours for each node
        nodes = defaultdict(list)
        for n1, n2 in edges:
            nodes[n1].append(n2)
            nodes[n2].append(n1)

        visited = set()
        components = 0

        def bfs(node):
            q = deque([node])
            visited.add(node)
            # search all nodes connected to start node and add them to visited
            while q:
                node = q.popleft()
                neighbors = nodes[node]
                for nb in neighbors:
                    if nb not in visited:
                        q.append(nb)
                        visited.add(nb)

        # bfs on non visted node, search its component, move to next
        for node in range(n):
            if node not in visited:
                components += 1
                bfs(node)

        return components
