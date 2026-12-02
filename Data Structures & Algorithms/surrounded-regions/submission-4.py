class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS = len(board)
        COLS = len(board[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        def bfs(row, col):
            visited = set()
            visited.add((row,col))
            q = deque()
            q.append((row,col))

            while q:
                r, c = q.popleft()

                if r == 0 or r == ROWS-1 or c == 0 or c == COLS-1:
                    return
                
                for dr, dc in directions:
                    nr = dr+r
                    nc = dc + c

                    if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS and board[nr][nc] == "O" and (nr,nc) not in visited:
                        q.append((nr,nc))
                        visited.add((nr,nc))
            
            for coords in visited:
                r, c = coords
                board[r][c] = "X"
        
        for row in range(1, ROWS):
            for col in range(1, COLS):
               if board[row][col] == "O":
                   bfs(row,col)
    
        