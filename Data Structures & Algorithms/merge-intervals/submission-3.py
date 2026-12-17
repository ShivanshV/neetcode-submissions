class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        startInterval = intervals[0][0]
        endInterval = intervals[0][1]
        res = []
        for start, end in intervals[1:]:
            if endInterval >= start:
                endInterval = max(endInterval, end)
            else:
                res.append([startInterval,endInterval])
                startInterval = start
                endInterval = end
        
        res.append([startInterval, endInterval])

        return res
