from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        def finished():
            for row in range(len(grid)):
                for col in range(len(grid[0])):
                    if grid[row][col] == 1:
                        return False

            return True

        def inRange(row, col):
            if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]):
                return False
            return True

        def bfs():
            t = 0
            while rotting:
                # expand a front on all rotting fruit
                for _ in range(len(rotting)):
                    row, col = rotting.popleft()

                    directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
                    for d in directions:
                        r, c  = row + d[0], col + d[1]
                        if inRange(r, c) and grid[r][c] == 1:
                            grid[r][c] = 2
                            rotting.append((r, c))

                t += 1
            # return t-1 because last check doesnt add rot any new fruit
            return t - 1

        rotting = deque()
        
        # get start points for bfs
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    rotting.append((row, col))

        if finished(): return 0   
        if not rotting: return -1      
        t = bfs()
        
        return t if finished() else -1