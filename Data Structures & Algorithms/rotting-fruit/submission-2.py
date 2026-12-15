class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        q = deque()
        ROWS = len(grid)
        COLS = len(grid[0])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c,0))
        
       
        minTime = 0
        
        
        while q:

            r, c, time = q.popleft()
            

            for dr,dc in directions:
                nr = dr + r
                nc = dc + c

                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                    q.append((nr,nc,time+1))
                    grid[nr][nc] = 2
                    minTime = time+1
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return minTime