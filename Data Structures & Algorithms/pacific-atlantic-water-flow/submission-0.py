class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        q = deque()
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        def bfs():
            seen = set()
            for coord in q:
                seen.add(coord)
            
        

            while q:
                row, col = q.popleft()

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc
                    if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS and (nr,nc) not in seen and heights[nr][nc] >= heights[row][col]:
                        q.append((nr,nc))
                        seen.add((nr,nc))
                        
            
            return seen

        for r in range(ROWS):
            q.append((r, 0))
        
        for c in range(COLS):
            q.append((0, c))
        
        pacific = bfs()

        for r in range(ROWS):
            q.append((r, COLS-1))
        
        for c in range(COLS):
            q.append((ROWS-1, c))
        
        atlantic = bfs()

        temp = atlantic & pacific
        res = []
        #print(atlantic)
        #print(pacific)
       # print(res)
        for coords in temp:
            res.append([coords[0],coords[1]])


        return res        
