from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        rows = len(heights)
        cols = len(heights[0])

        def inRange(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return False
            return True

        def bfs(q):
            visited = set()
            while q:
                r, c = q.popleft()
                visited.add((r, c))
                directions = ((1,0), (0,1), (-1,0), (0,-1))
                for d in directions:
                    nr, nc = r + d[0], c + d[1]
                    if inRange(nr, nc) and (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]:
                        q.append((nr, nc))
                        visited.add((nr, nc))

            return visited

        atlanticQ = deque()
        pacificQ = deque()

        for row in range(rows):
            for col in range(cols):
                if row == 0 or col == 0:
                    pacificQ.append((row, col))
                if row == rows - 1 or col == cols - 1:
                    atlanticQ.append((row, col))

        atlanticVisited = bfs(atlanticQ)
        pacificVisited = bfs(pacificQ)    

        return list(atlanticVisited & pacificVisited)



