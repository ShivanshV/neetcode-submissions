class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 1, 1
        index = n-2
        #1 2 3 4 5
        #5 3 2 1 1
        while index >= 0:
            temp = one
            one = one + two
            two = temp
            index-=1
        return one