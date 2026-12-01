class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        temp = []
        
        def helper(index, curr):
            if index == len(nums) or curr > target:
                return
            
            if curr == target:
                res.append(temp.copy())
                return

            temp.append(nums[index])

            helper(index, curr+nums[index])

            temp.pop()

            helper(index + 1, curr)
        
        helper(0, 0)

        return res


            