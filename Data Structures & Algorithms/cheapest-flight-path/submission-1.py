import heapq
from collections import defaultdict, deque

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        q = deque([(0, src)])
        dist = defaultdict(int)
        frontier = 0

        for u, v, w in flights:
            adj[u].append((w, v))
        
        for i in range(n):
            dist[i] = float("inf")
        dist[src] = 0

        while q and frontier < k + 1:
            for _ in range(len(q)):
                w, node = q.popleft()
                for w_nei, nei in adj[node]:
                    if w + w_nei < dist[nei]:
                        dist[nei] = w + w_nei
                        q.append((w + w_nei, nei))
                    
            frontier += 1

        return -1 if dist[dst] == float("inf") else dist[dst]