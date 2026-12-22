import heapq
from collections import defaultdict

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        heap = []
        visited = set()
        x0, y0 = points[0]
        cost = 0
        heapq.heappush(heap, (0, x0, y0))

        while len(visited) < len(points):
            # pop the cheapest edge leading out of the tree
            dist, x1, y1 = heapq.heappop(heap)
            # already reached node in tree
            if (x1, y1) in visited:
                continue
            # add the point to the tree and pay for its edge
            visited.add((x1, y1))
            cost += dist
            # push the distance from this new point to every other point
            # (just this edge's cost, not a running total like Dijkstra)
            for x2, y2 in points:
                if (x2,y2) not in visited:
                    heapq.heappush(heap, (abs(x2-x1) + abs(y2-y1), x2, y2))

        return cost


