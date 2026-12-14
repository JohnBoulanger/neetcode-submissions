class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        dp[m-1][n-1] = 1

        def inRange(r, c):
            if r < 0 or c < 0 or r >= m or c >= n:
                return False
            return True
       
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                # skip base case
                if c == n-1 and r == m-1:
                    continue
                # paths from r,c is paths below + paths to right
                below = 0 if not inRange(r + 1, c) else dp[r+1][c]
                right = 0 if not inRange(r, c + 1) else dp[r][c+1]
                dp[r][c] = below + right

        return dp[0][0]