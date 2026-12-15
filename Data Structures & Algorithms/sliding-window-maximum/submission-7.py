class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        heap = []
        for i in range(k):
            heap.append((-nums[i], i))
        
        heapq.heapify(heap)

        for i in range(len(nums)-(k-1)):
            res.append(-heap[0][0])
            if heap[0][0] == -nums[i]:
                heapq.heappop(heap)
            
            while heap and heap[0][1] < i:
                heapq.heappop(heap)
            if i+k < len(nums):
                heapq.heappush(heap,(-nums[i+k], i+k))
        
                
         
        #print(heap)

        return res
