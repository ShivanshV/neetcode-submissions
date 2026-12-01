class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        lenR = len(grid)
        lenC = len(grid[0])

        def dfs(row, col):
            if row < 0 or row >= lenR or col < 0 or col >= lenC or grid[row][col] == 0:
                return 0
            
            grid[row][col] = 0

            return 1 + dfs(row+1,col) + dfs(row-1,col) + dfs(row,col+1) + dfs(row,col-1)
        
        maxArea = 0
        for row in range(lenR):
            for col in range(lenC):
                if grid[row][col] == 1:
                    area = dfs(row,col)
                    maxArea = max(area, maxArea)
        
        return maxArea

