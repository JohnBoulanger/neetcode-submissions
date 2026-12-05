class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    # take solution with smallest coin total that uses coin to get to i amt
                    dp[i] = min(dp[i-coin] + 1, dp[i])

        return dp[amount] if dp[amount] != float("inf") else -1
