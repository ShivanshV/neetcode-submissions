class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        def combination(index, total, curr):
            if index == len(nums) or total > target:
                return
            
            if total == target:
                res.append(curr.copy())
                return
            
            curr.append(nums[index])
            combination(index, total+nums[index], curr)

            curr.pop()

            combination(index+1, total, curr)
        
        combination(0,0,[])

        return res
            
            