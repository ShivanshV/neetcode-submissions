class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def dfs(end, index, dp: List[int]) -> int:
            if index >= end:
                return 0
            
            if dp[index] != -1:
                return dp[index]
            
            dp[index] = max(nums[index] + dfs(end, index+2, dp), dfs(end, index+1, dp))

            return dp[index]
        
        if len(nums) == 1:
            return nums[0]
        
        maxStart = dfs(len(nums)-1, 0, [-1]*(len(nums)))
        maxEnd = dfs(len(nums), 1, [-1]*len(nums))

        #print(maxStart)

        return max(maxStart, maxEnd)