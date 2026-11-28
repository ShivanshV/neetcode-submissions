class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxVals = []
        left = 0
        right = k-1

        for i in range(k):
            heapq.heappush(maxVals, (-nums[i],i))

        #print( maxVals)
        
        res = []

        while left < len(nums)-(k-1):
            if right+1-left < k:
                right+=1
                heapq.heappush(maxVals, (-nums[right],right))
                #print(n)


            while maxVals and maxVals[0][1] < left:
                heapq.heappop(maxVals)  #could be the max in range or not
            if maxVals[0][1] > left:
              #  print(f"{-maxVals[0][0]} 1st")
                res.append(-maxVals[0][0])

            elif maxVals[0][1] == left:
               # print(f"{-maxVals[0][0]} 2nd")
                res.append(-heapq.heappop(maxVals)[0] )
            
            
            left+=1

        return res
        
        