from collections import defaultdict, deque
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        neighbors = defaultdict(list)    

        def bfsFind(a, b):
            visited = set()
            q = deque([a])
            while q:
                node = q.popleft()
                for nb in neighbors[node]:
                    if nb == b:
                        return True
                    if nb not in visited:
                        visited.add(nb)
                        q.append(nb)

            return False


        for a, b in edges:
            # bfs current tree we have to see if we can reach b from a 
            if bfsFind(a, b):
                return [a, b]
            neighbors[a].append(b)
            neighbors[b].append(a)

        return []

        

        