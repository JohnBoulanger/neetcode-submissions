from collections import defaultdict

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        parent = {i: i for i in range(1, len(edges) + 1)}
        
        # return root node for node a 
        def find(a):
            node = a
            while node != parent[node]:
                node = parent[node]

            # set all nodes in paths parent to new root
            while a != parent[a]:
                parent[a], a = node, parent[a]
            return node

        # update root node for b to be parent of node a's root
        def union(a, b):
            rootA = find(a)
            rootB = find(b)
            parent[rootB] = rootA

        for a, b in edges:
            # nodes share the same root
            if find(a) == find(b):
                return [a, b]
            union(a, b)

        return []