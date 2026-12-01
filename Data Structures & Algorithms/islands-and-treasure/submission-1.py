class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        
        
        q = deque()
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    q.append((row,col,0))

        
        

        while q:
            r, c, dist = q.popleft()
            

            
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                #print("test")
                if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS and grid[nr][nc] == 2147483647:
                    print(f"{nr},{nc} {dist+1}")
                    grid[nr][nc] = dist+1
                    q.append((nr,nc, dist+1))
            
        
        
        
        

                


