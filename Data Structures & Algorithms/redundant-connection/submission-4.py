from collections import defaultdict

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        parent = {i: i for i in range(1, len(edges) + 1)}
        
        # return root node for node a 
        def find(a):
            while a != parent[a]:
                a = parent[a]
            return a

        # update root node for b to be parent of node a
        def union(a, b):
            rootA = find(a)
            rootB = find(b)
            parent[rootB] = rootA

        for a, b in edges:
            if find(a) == find(b):
                return [a, b]
            union(a, b)

        return []