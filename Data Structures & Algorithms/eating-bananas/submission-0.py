class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)

        def findHours(rate):
            Totaltime = 0
            for pile in piles:
                time = pile//rate
                if pile%rate != 0:
                    time+=1
                Totaltime+=time
            return Totaltime

        while low < high:
            mid = low + ((high -low) // 2)

            hour = findHours(mid)
            if hour > h:
                low = mid+1
            else:
                high = mid
        
        return high


        
        
        
        return findHours(1)
