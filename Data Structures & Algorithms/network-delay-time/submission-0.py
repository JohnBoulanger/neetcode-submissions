import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = defaultdict(int)
        adj = defaultdict(list)

        # build adjacency list and set node travel times to infinity
        for u, v, t in times:
            adj[u].append((v, t))
        for i in range(1, n+1):
            dist[i] = float("inf")
        dist[k] = 0

        def dijkstra():
            # start with node k
            q = [(0, k)]
            heapq.heapify(q)

            while q:
                t, node = heapq.heappop(q)
                for nei, t_nei in adj[node]:
                    # only add if found new shorter distance
                    if t + t_nei < dist[nei]:              
                        heapq.heappush(q, (t + t_nei, nei))
                        dist[nei] = t + t_nei

        dijkstra()
        return max(dist.values()) if max(dist.values()) != float("inf") else -1