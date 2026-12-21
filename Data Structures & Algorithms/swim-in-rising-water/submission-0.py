import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = {(0, 0)}
        heap = [(grid[0][0], 0, 0)]   # border cells, lowest height first
        t = 0

        while heap:
            height, r, c = heapq.heappop(heap)
            t = max(t, height)        # water must rise to this cell's height (store most expensive t)
            if (r, c) == (n - 1, n - 1):
                return t

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    heapq.heappush(heap, (grid[nr][nc], nr, nc))