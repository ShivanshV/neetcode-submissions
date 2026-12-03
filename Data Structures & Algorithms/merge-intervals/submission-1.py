class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        start, end = intervals[0]

        res = []

        for interval in intervals:
            tempS, tempEnd = interval
            if end >= tempS:
                end = max(end,tempEnd)
            else:
                res.append([start,end])
                start = tempS
                end = tempEnd
        
        if not res or res[len(res)-1][0] != start:
            res.append([start,end])
        
        return res