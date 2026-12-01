class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        lenR = len(grid)
        lenC = len(grid[0])
        def dfs(row, col):
            if row < 0 or row >= lenR or col < 0 or col >= lenC or grid[row][col] != "1":
                return
            
            grid[row][col] = "0"

            dfs(row+1, col)
            dfs(row-1, col)
            dfs(row, col+1)
            dfs(row, col-1)

        islands = 0

        for row in range(lenR):
            for col in range(lenC):
                #print(grid[row][col])
                if grid[row][col] == "1":
                    islands+=1
                    dfs(row,col)
        
        return islands
