from collections import deque

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        rows, cols = len(matrix), len(matrix[0])
        dp = [[0] * cols for _ in range(rows)]

        def inRange(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return False
            return True

        def dfs(r, c):
            directions = ((1,0), (0,1), (-1,0), (0,-1))
            # found existing searched path
            if dp[r][c] != 0:
                return dp[r][c]
            dp[r][c] = 1
            for d in directions:
                nr, nc = r + d[0], c + d[1]
                if inRange(nr,nc) and matrix[r][c] < matrix[nr][nc]:
                    # search in valid directions and save best
                    dp[r][c] = max(dp[r][c], dfs(nr, nc) + 1)

            return dp[r][c]

        ans = 1
        for r in range(rows):
            for c in range(cols):
                ans = max(ans, dfs(r, c))

        return ans