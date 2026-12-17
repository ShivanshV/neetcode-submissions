class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height)-1
        leftHeight = height[left]
        rightHeight = height[right]


        totalWater = 0


        while left < right:
            if leftHeight <= rightHeight:
                if height[left] > leftHeight:
                    leftHeight = height[left]
                else:
                    totalWater += (leftHeight - height[left])
                    left+=1
               #     print("test")
               # print(f"left {totalWater} {left} {right}")
                
            else:
                if height[right] > rightHeight:
                    rightHeight = height[right]
                else:
                    totalWater += (rightHeight - height[right])
                    right-=1
              #  print(f"right {totalWater} {right}")
                
                
            
            
        
        return totalWater

                

        