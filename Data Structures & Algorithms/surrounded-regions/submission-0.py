from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        rows = len(board)
        cols = len(board[0])
        totalVisited = set()

        def inRange(r,c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return False
            return True

        def bfs(r, c):
            q = deque([(r,c)])
            visited = set()
            visited.add((r,c))

            # bfs on region
            while q:
                r, c = q.popleft()
                directions = ((1,0), (0,1), (-1,0), (0,-1))
                for d in directions:
                    nr, nc = r + d[0], c + d[1]
                    if inRange(nr,nc) and (nr, nc) not in visited and board[nr][nc] == "O":
                        q.append((nr,nc))
                        visited.add((nr,nc))

            # see if any in region are border, if so dont swap to X, otherwise change to X
            for r, c in visited:
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                    return visited

            for r, c in visited:
                board[r][c] = "X"

            return visited

        for r in range(rows):
            for c in range(cols):
                if (r, c) not in totalVisited and board[r][c] == "O":
                    totalVisited |= bfs(r, c)

        return
