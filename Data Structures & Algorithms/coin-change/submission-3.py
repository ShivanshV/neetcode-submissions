class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1] * (amount+1)

        def helper(index, total):
            if total == 0:
                return 0
            
            if index < 0:
                return float("infinity")
            
          
            
            if dp[total] != -1:
                return dp[total]
            take = float("infinity")
            if total-coins[index] >= 0:
                take = 1 + helper(index,total-coins[index])
            dp[total] = min(take, helper(index-1, total))

            return dp[total]
        
        res = helper(len(coins)-1, amount)
        if res == float("infinity"):
            return -1
        return res
        
        

