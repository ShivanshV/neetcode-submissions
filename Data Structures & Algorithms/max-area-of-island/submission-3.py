class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        def bfs(row,col):
            q = deque()
            q.append((row,col))
            total = 0
            coordinates = [(1,0), (-1,0), (0,1), (0,-1)]

            while q:
                r, c = q.pop()
                if grid[r][c] == 1:
                    total+=1
                    grid[r][c] = 0
                else:
                    continue
                
                for dr, dc in coordinates:
                    nr = r + dr
                    nc = c + dc

                    if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS:
                        q.append((nr,nc))
            
            return total
        
        maxTotal = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    total = bfs(r,c)
                    maxTotal = max(total, maxTotal)
        
        return maxTotal



                


