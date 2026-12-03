class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:


        erase = 0
        intervals.sort()

        start, end = intervals[0]

        for interval in intervals[1:]:
            newStart, newEnd = interval
            #print(interval)
            #print(f"{end} {newStart}")
            if end > newStart:
                
                end = min(end,newEnd)
                erase+=1
            else:
                end = newEnd
        
        return erase

"""
        end > newStart:
            take the minimum of two ends
            increment erase
        end <= newStart:
            save the new end value"""