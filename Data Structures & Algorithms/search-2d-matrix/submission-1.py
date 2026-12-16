class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 6 -> (1, 2).  row : num//COLS col: num%COLS
        ROWS = len(matrix)
        COLS = len(matrix[0])
        low = 0
        high = ROWS*COLS-1

        while low <= high:
            mid = low + (high - low) // 2

            num = matrix[mid//COLS][mid%COLS]
            #print(num)
            if num > target:
                high = mid - 1
            elif num < target:
                low = mid + 1
            else:
                return True
        
        return False

            

        