import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        heap = [(grid[0][0], 0, 0)]
        visited = set()
        visited.add(grid[0][0])
        t = 0
        
        while heap:
            height, r, c = heapq.heappop(heap)
            
            t = max(t, height)
            if r == n-1 and c == n-1:
                return t
            
            directions = ((1,0), (0,1), (-1,0), (0,-1))
            for d in directions:
                nr, nc = r + d[0], c + d[1]
                if nr >= 0 and nc >= 0 and nr < n and nc < n and grid[nr][nc] not in visited:
                    visited.add(grid[nr][nc])
                    heapq.heappush(heap, (grid[nr][nc], nr, nc))
        