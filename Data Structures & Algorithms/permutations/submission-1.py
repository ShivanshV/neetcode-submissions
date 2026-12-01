class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        temp = []

        def helper(selected):
           
            
            if len(temp) == len(nums):
                res.append(temp.copy())
                return
            
            for i in range(len(nums)):
                if not selected[i]:
                    selected[i] = True
                    temp.append(nums[i])
                    helper(selected)

                    selected[i] = False
                    temp.pop()
                
        
        helper([False] * len(nums))

        return res