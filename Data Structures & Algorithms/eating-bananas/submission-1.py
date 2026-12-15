class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        # hours > h then increase rate
        # hours <= h then decrease the rate

        def calcHours(rate):
           # print("calc")
            total = 0
            for pile in piles:
                if rate >= pile:
                    total+=1
                else:
                    total+= (pile//rate)
                    if pile%rate != 0:
                        total+=1
            
            return total
        
        while low < high:
            mid = low + (high-low) // 2

            hours = calcHours(mid)
            print("test")
            if hours > h:
                low = mid + 1
            else:
                high = mid
        
        return low

