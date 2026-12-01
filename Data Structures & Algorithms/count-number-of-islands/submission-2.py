from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()

        def inRange(row, col, grid):
            if row >= len(grid) or row < 0 or col >= len(grid[0]) or col < 0 :
                return False
            return True

        def bfs(row, col, visited, grid):
            q = deque([(row, col)])
            visited.add((row, col))
            # add all potential directions we can search to the queue until its empty
            while q:
                row, col = q.popleft()
                directions = [[1,0], [0, 1], [-1,0], [0,-1]]
                for d in directions:
                    # search new land on island to mark all of it as visited
                    if (row + d[0], col + d[1]) not in visited and inRange(row + d[0], col + d[1], grid) and grid[row + d[0]][col + d[1]] == "1":
                        visited.add((row + d[0], col + d[1]))
                        q.append((row + d[0], col + d[1]))

            return

        islands = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                # expand on newly found island
                if (row, col) not in visited and grid[row][col] == "1":
                    bfs(row, col, visited, grid)
                    islands += 1

        return islands    
                
