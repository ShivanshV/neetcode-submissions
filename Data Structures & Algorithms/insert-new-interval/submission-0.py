class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

           #[1,2] [2,15] [4,6] [7,8] [9,20]

         res = []


         start = newInterval[0]
         end = newInterval[1]
         curr = 0
         for i in range(len(intervals)):
            if newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
                
            else:
                start = min(intervals[i][0],newInterval[0])
                curr = i
                break
         print(curr)
        

        
         while curr < len(intervals):
            if newInterval[1] < intervals[curr][0]:
                break
            if newInterval[1] <= intervals[curr][1]:
                end = intervals[curr][1]
                curr+=1
                break
            curr+=1
         #print(curr)
         res.append([start,end])

         while curr < len(intervals):
            res.append(intervals[curr])
            curr+=1
        
         return res






        
                


