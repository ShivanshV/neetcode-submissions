class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [-1] * len(nums)

        def dfs(index):
            nonlocal dp
            if index >= len(nums):
                return 0
            
            if dp[index] != -1:
                return dp[index]
            
            dp[index] = max(nums[index] + dfs(index+2), dfs(index+1))

            return dp[index]
        
        return dfs(0)
        

        