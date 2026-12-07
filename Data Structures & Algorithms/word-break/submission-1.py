class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordSet = set(wordDict)
        n = len(s)
        dp = [False for _ in range(n + 1)]
        dp[n] = True

        for i in range(n-1, -1, -1):
            # find split point between i and n -> j where dp[j] = true and s[i-j] in dict
            for j in range(i, n + 1):
                if dp[j] == True and s[i:j] in wordSet:
                    dp[i] = True

        return dp[0]