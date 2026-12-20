class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[0] * len(coins) for _ in range(amount + 1)]

        # one way to make $0 for any number of coins (base case)
        for coin in range(len(coins)):
            dp[0][coin] = 1

        for coin in range(len(coins)):
            for amt in range(1, amount+1):
                # ways we can get amt from previous coin-1 coins
                if coin > 0:
                    dp[amt][coin] += dp[amt][coin-1]
                # ways we can get amt using coin coins and adding one new coin of price $coin
                if amt - coins[coin] >= 0:
                    dp[amt][coin] += dp[amt - coins[coin]][coin]

        return dp[-1][-1]
