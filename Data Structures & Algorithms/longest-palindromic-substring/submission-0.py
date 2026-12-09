class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        # dp[i][j] tells you whether s[i:j+1] is a palindrome
        dp = [[False] * n for _ in range(n)]
        best = [0,0]

        # start from the last row down
        for i in range(n - 1, -1, -1):
            for j in range(i,n):
                if (j-i <= 1 and s[i] == s[j]) or (i < n-1 and j > 0 and s[i] == s[j] and dp[i+1][j-1] == True):
                    dp[i][j] = True
                    if j-i > (best[1] - best[0]):
                        best[0], best[1] = i, j

        return s[best[0] : best[1] + 1]


