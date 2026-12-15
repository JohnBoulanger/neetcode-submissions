from collections import deque, defaultdict

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        def bfsFind(a, b):
            q = deque([a])
            visited = set()
            while q:
                # expand on current node
                cur = q.popleft()
                for nei in adj[cur]:
                    if nei == b:
                        return True
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
    
            return False

        for a, b in edges:
            if bfsFind(a, b):
                return [a, b]
            adj[a].append(b)
            adj[b].append(a)

        return []

                

