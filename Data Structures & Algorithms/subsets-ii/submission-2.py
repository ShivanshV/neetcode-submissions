class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        curr = []
        res = []
        nums.sort()
        def subsets(index):
            if index == len(nums):
                res.append(curr.copy())
                return
            
            curr.append(nums[index])
            subsets(index+1)

            curr.pop()

            while index < len(nums)-1:
                if nums[index] == nums[index+1]:
                    index+=1
                else:
                    break
            

            subsets(index+1)
        
        subsets(0)

        return res