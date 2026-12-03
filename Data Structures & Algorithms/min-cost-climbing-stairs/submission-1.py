class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        
        costOne = cost[0]
        costTwo = cost[1]

        for i in range(2,n):
            temp = costTwo 
            costTwo = cost[i] + min(costOne, costTwo)
            costOne = temp
            
        
        return min(costOne, costTwo)