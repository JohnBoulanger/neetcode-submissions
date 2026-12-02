from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        def inRange(row, col):
            if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
                return False
            return True

        def bfs(row, col):
            area = 1
            q = deque([(row, col)])
            directions = [[1,0], [0,1], [-1, 0], [0, -1]]

            while q:
                row, col = q.popleft()
                for d in directions:
                    if inRange(row + d[0], col + d[1]) and (row + d[0], col + d[1]) not in visited and grid[row + d[0]][col + d[1]] == 1:
                        visited.add((row + d[0], col + d[1]))
                        q.append((row + d[0], col + d[1]))
                        area += 1

            return area

        largest = 0
        visited = set()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if (row, col) not in visited and grid[row][col] == 1:
                    visited.add((row, col))
                    area = bfs(row, col)
                    # update size of island
                    largest = max(area, largest)

        return largest