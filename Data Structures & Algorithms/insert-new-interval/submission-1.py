class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0
        res = []
        while i < len(intervals):
            if newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else:
                break
            i+=1
        
        intervalLow = newInterval[0]
        intervalHigh = newInterval[1]
        while i < len(intervals):
            if newInterval[1] >= intervals[i][0]:
                intervalLow = min(intervalLow, intervals[i][0])
                intervalHigh = max(intervalHigh, intervals[i][1])
            else:
                break
            
            i+=1
        
        res.append([intervalLow,intervalHigh])

        while i < len(intervals):
            res.append(intervals[i])
            i+=1
        

        return res
