class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        dp = [-1] * (amount+1)
        def dfs(amt):
            
            if amt > amount:
                return float("infinity")
            
            if amt == amount:
                return 0
            
            if dp[amt] != -1:
                return dp[amt]
            
            res = float("infinity")
            for i in range(len(coins)):
                temp = 1 + dfs(amt+coins[i])
                res = min(res, temp)
            
            dp[amt] = res
            return dp[amt]

            
        
        res = dfs(0)
        if res == float("infinity"):
            return -1
        return res
            
