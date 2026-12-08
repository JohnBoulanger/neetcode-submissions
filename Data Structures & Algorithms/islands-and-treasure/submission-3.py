from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        rows, cols = len(grid), len(grid[0])

        def inRange(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return False
            return True

        def bfs(row, col, q):
            visited = set() 
            dist = 0
            while q:
                dist += 1
                # process front
                for _ in range(len(q)):
                    r, c = q.popleft()
                    directions = ((1,0), (0,1), (-1,0), (0,-1))
                    for d in directions:
                        nr, nc = r + d[0], c + d[1]
                        if inRange(nr, nc) and (nr, nc) not in visited and grid[nr][nc] != 0 and grid[nr][nc] != -1:
                            visited.add((nr,nc))
                            grid[nr][nc] = min(grid[nr][nc], dist)
                            q.append((nr,nc))

        q = deque()
        for r in range(rows):
            for c in range(cols):
                # bfs on treasure chests
                if grid[r][c] == 0:
                    q.append((r,c))

        bfs(r, c, q)
        return