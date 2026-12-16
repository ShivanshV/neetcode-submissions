class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
    
        dp = {}
        def longest(index, prev):
            
            if index == len(nums):
                return 0
  
            if (index, prev) in dp:
                return dp[(index, prev)]
            
          #  print(f"{index} {nums[index]} {prev}")
            path = 0
            if nums[index] > prev:
                path = 1 + longest(index+1, nums[index])
            dp[(index, prev)] = max(path, longest(index+1,prev))
            

            return dp[(index, prev)]
        
        return longest(0,-1001)

            

       