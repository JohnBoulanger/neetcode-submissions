import math, heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distanceToOrigin = [(math.sqrt((point[0] ** 2) + (point[1] ** 2)), point) for point in points]

        # sorts by first item in tuple (distanceToOrigin, point)
        heapq.heapify(distanceToOrigin)

        res = []

        while len(res) < k:
            res.append(heapq.heappop(distanceToOrigin)[1])

        return res