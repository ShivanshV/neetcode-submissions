class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(-1,0),(1,0),(0,1),(0,-1)]
        ROWS = len(grid)
        COLS = len(grid[0])

        def bfs(row, col):
            q = deque()
            q.append((row,col))
            grid[row][col] = "0"

            while q:
                r , c = q.popleft()

                

                for dr, dc in directions:
                    nr = dr + r
                    nc = dc + c

                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == "1":
                        q.append((nr,nc))
                        grid[nr][nc] = "0"
            
            return 1
            
            
        
        total = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    total += bfs(r,c)
                    
        
        return total

        