from collections import defaultdict, deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        neighbors = defaultdict(list)
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        def bfs():
            visited = set()
            q = deque([(0, None)])
            visited.add(0)
            while q:
                node, parent = q.popleft()
                for nb in neighbors[node]:
                    # found cycle since we already visited this node and its not a parent current node
                    if nb in visited and nb != parent:
                        return False
                    if nb not in visited:
                        q.append((nb, node))
                        visited.add(nb)

            # make sure we've visited all n nodes, otherwise also not tree
            return len(visited) == n

        # start at node 0 and walk down tree
        return bfs()