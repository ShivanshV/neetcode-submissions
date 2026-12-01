class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        temp = []
        nums.sort()

        def helper(index):
            if index == len(nums):
                res.append(temp.copy())
                return
            
            if index > len(nums):
                return
            
            temp.append(nums[index])
            helper(index+1)

            temp.pop()

            while index + 1 < len(nums) and nums[index] == nums[index+1]:
                index+=1
            
            helper(index+1)
        
        helper(0)

        return res
        