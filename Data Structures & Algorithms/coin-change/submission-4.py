class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1] * (amount + 1)

        def helper(total):
            if total == 0:
                return 0

            if dp[total] != -1:
                return dp[total]

            best = float("inf")

            for coin in coins:
                if total - coin >= 0:
                    best = min(best, 1 + helper(total - coin))

            dp[total] = best
            return best
        
        res = helper(amount)
        if res == float("infinity"):
            return -1
        return res
        
        

