class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        temp = []
        candidates.sort()
        def combination(index, curr):
            if curr == target:
                res.append(temp.copy())
                return
                
            if index == len(candidates) or curr > target:
                return
            
            
            
            temp.append(candidates[index])
            combination(index+1,curr+candidates[index])
            temp.pop()

            while index + 1 < len(candidates) and candidates[index] == candidates[index+1]:
                index+=1
            
            combination(index+1, curr)
        
        combination(0,0)

        return res
            