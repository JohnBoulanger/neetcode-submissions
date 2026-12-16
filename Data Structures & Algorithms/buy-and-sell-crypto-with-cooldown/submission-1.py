class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [0] * n

        hold = -prices[0]

        # 3 options per day (buy, sell, skip)
        for i in range(1, n):
            hold = max(hold, (0 if i < 2 else dp[i-2]) - prices[i])
            dp[i] = max(dp[i-1], hold + prices[i])
            
        return dp[n-1]
            
