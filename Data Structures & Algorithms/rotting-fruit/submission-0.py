class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        q = deque()
        totalTime = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c,0))
        
        while q:
            row, col, time = q.popleft()
            

            for dr, dc in directions:
                nr = dr + row
                nc = dc + col

                if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    q.append((nr,nc, time+1))
                    totalTime = max(totalTime, time+1)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        
        return totalTime
                    

