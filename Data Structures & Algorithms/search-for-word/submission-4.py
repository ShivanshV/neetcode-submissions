class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        boardRow = len(board)
        boardCol = len(board[0])
        visited = []
        
        for r in range(boardRow):
            visited.append([])
            for c in range(boardCol):
                visited[r].append(False)
        
        def helper(row, col, index):
            if index == len(word):
                return True
            
            if row < 0 or row >= boardRow or col < 0 or col >= boardCol:
                return False
            
            if visited[row][col]:
                return False
            
            
            if board[row][col] == word[index]:
                visited[row][col] = True

                if (helper(row+1,col, index+1) or
                helper(row-1,col, index+1) or
                helper(row,col+1, index+1) or
                helper(row,col-1, index+1)):
                    return True
            
                visited[row][col] = False
            
            return False
        
        for r in range(boardRow):
            
            for c in range(boardCol):
                if helper(r,c,0):
                    return True
        
        return False

            

                
            