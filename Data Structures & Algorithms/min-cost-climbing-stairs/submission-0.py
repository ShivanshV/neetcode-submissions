class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        minCosts = [0] * (n + 1)
        minCosts[0] = cost[0]
        minCosts[1] = cost[1]

        for i in range(2,n):
            minCosts[i] = cost[i] + min(minCosts[i-1], minCosts[i-2])
        
        return min(minCosts[n-1], minCosts[n-2])