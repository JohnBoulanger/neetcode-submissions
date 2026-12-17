class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        if amount == 0:
            return 1

        # dp[amt][coin] = ways to make amt using only coins up to index coin
        dp = [[0] * len(coins) for _ in range(amount + 1)]

        # one way to make 0: take nothing
        for c in range(len(coins)):
            dp[0][c] = 1

        # go one coin column at a time so each combination is built in one order
        for coin in range(len(coins)):
            for amt in range(1, amount + 1):
                # ways that use this coin at least once:
                # ways to make amt - coin with coins up to this one (same column)
                if amt - coins[coin] >= 0:
                    dp[amt][coin] += dp[amt - coins[coin]][coin]
                # ways that never use this coin:
                # same amount with earlier coins (previous column)
                if coin != 0:
                    dp[amt][coin] += dp[amt][coin - 1]

        return dp[amount][-1]