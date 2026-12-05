from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        res = []
        rows = len(heights)
        cols = len(heights[0])

        def inRange(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return False
            return True

        def bfs(row, col):
            q = deque([(row, col)])
            pacific = (row == 0 or col == 0)
            atlantic = (row == rows - 1 or col == cols - 1)
            if atlantic and pacific:
                res.append([row, col])
                return
            visited = set()
            visited.add((row,col))
            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    directions = ((1,0), (0,1), (-1,0), (0,-1))
                    for d in directions:
                        nr, nc = r + d[0], c + d[1]
                        # check only in directions lower or equal to current height
                        if inRange(nr,nc) and heights[nr][nc] <= heights[r][c]:
                            # borders pacific
                            if nr == 0 or nc == 0:
                                pacific = True
                            # borders atlantic
                            if nr == rows - 1 or nc == cols - 1:
                                atlantic = True
                            # flows to both
                            if atlantic and pacific:
                                res.append([row, col])
                                return
                            # add new places to queue
                            if (nr, nc) not in visited:
                                visited.add((nr,nc))
                                q.append((nr,nc))

        for r in range(rows):
            for c in range(cols):
                bfs(r, c)

        return res

