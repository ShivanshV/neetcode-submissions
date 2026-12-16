class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        visited = set()
        for num in nums:
            visited.add(num)
        
        longest = 0
        for num in visited:
            temp = 0
            if num-1 not in visited:
                while num in visited:
                    temp+=1
                    num+=1
                longest = max(temp, longest)
        
        return longest
