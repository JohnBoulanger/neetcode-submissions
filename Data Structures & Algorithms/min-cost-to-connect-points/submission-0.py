import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # edges hold all distances from all points to all other points
        edges = []
        n = len(points)
        for u, pointA in enumerate(points):
            for v, pointB in enumerate(points):
                if u == v:
                    continue
                xa, ya = pointA
                xb, yb = pointB
                edges.append((abs(xb-xa) + abs(yb-ya), u, v))

        heapq.heapify(edges)
        seen = set()

        total = 0

        parent = list(range(n))
        
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            pa, pb = find(a), find(b)
            if pa == pb:
                return False
            parent[pb] = parent[pa]
            return True

        # edges added (n-1 to connect all)
        added = 0
        while added < n-1:
            dist, u, v = heapq.heappop(edges)
            if union(u, v): # not connected yet
                seen.add(u)
                seen.add(v)
                total += dist
                added += 1

        return total