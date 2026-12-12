from collections import defaultdict, deque
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        adj = defaultdict(list)    

        def bfsFind(a, b):
            visited = set()
            visited.add(a)
            q = deque([a])
            while q:
                node = q.popleft()
                for nei in adj[node]:
                    if nei == b:
                        return True
                    if nei not in visited:
                        visited.add(nei)
                        q.append(nei)

            return False


        for a, b in edges:
            # bfs current tree we have to see if we can reach b from a 
            if bfsFind(a, b):
                return [a, b]
            adj[a].append(b)
            adj[b].append(a)

        return []

        

        