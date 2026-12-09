class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = [float("inf")] * (amount + 1)
        coinSet = set(coins)

        # 0 coins needed to make amount 0
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coinSet:
                if i - coin >= 0:
                    # result is use of coins for amount i-coin + 1 coin thats in our set
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != float("inf") else -1