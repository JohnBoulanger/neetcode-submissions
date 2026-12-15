class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # keep shorter string in text1
        if len(text1) > len(text2):
            text1, text2 = text2, text1
        dp = [[0] * len(text2) for _ in range(len(text1))]
        
        best = 0
        for i in range(len(dp)):
            for j in range(len(dp[0])):                
                if text1[i] == text2[j]:
                    diag = dp[i-1][j-1] if i > 0 and j > 0 else 0
                    dp[i][j] = diag + 1
                # When the last letters don't match, at least one of them can't be part of the answer, so you take
                # the better of the two skips.
                else:
                    skip = 0 if i == 0 else dp[i-1][j]
                    keep = 0 if j == 0 else dp[i][j-1]
                    dp[i][j] = max(skip, keep)

        return dp[len(dp)-1][len(dp[0])-1]

