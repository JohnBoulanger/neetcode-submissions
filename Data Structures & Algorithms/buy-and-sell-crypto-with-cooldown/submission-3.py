class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        hold = -prices[0]
        dp = [0] * n
        for i in range(1, n):
            hold = max(hold, (0 if i < 2 else dp[i-2]) - prices[i])
            dp[i] = max(dp[i-1], hold + prices[i])

        return dp[-1]
