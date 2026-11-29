class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=  0
        right = len(nums)

        while left < right:
            middle = left + ((right-left)//2)

            if nums[middle] > target:
                right = middle
            elif nums[middle] <= target:
                left = middle+1

           
        
        return left-1 if nums[left-1] == target else -1