class Solution:
    def coinChange(self, coins, amount):
        # dp[i] = fewest coins to make amount i
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0   # base case: 0 coins needed for 0 amount

        # build dp array
        for coin in coins:
            for x in range(coin, amount + 1):
                dp[x] = min(dp[x], dp[x - coin] + 1)

        return dp[amount] if dp[amount] != float('inf') else -1
