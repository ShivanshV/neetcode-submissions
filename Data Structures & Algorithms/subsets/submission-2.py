class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def helper(nums, index, curr):
            if index == len(nums):
                res.append(curr.copy())
                return
            
            helper(nums, index+1, curr)
            curr.append(nums[index])
            helper(nums, index+1, curr)
            curr.pop()
        
        helper(nums, 0, [])
        return res
