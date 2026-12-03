"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        intervals.sort(key=lambda x:x.start)
        if not intervals:
            return 0
        end = []
        start = []
        maxRooms = 0
        curr = 0
        for interval in intervals:
            start.append(interval.start)
            end.append(interval.end)
        end.sort()
        
        index = 0
        endIndex = 0
        while index < len(start):
            if start[index] < end[endIndex]:
                curr+=1
                index+=1
                maxRooms = max(maxRooms, curr)
            else:
                endIndex+=1
                curr-=1
        
        return maxRooms

        



        #(1,2) (1,5) (1,9) (1,40) (2,5) (2,6) (2,7) (2,10)

       