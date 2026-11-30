class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        rows = len(board)
        cols = len(board[0])
        visit = [[False] * cols for _ in range(rows)]
        dirs= [(1,0),(0,1),(0,-1),(-1,0)]

        def backtrack(row,col,idx):
            if idx==len(word):
                return True
            if row<0 or row>=rows or col>=cols or col<0 or board[row][col]!=word[idx] or visit[row][col]:
                return False
            visit[row][col] = True
            for dr, dc in dirs:
                res = backtrack(row+dr,col+dc,idx+1)
                if res:
                    return True
            
            visit[row][col] = False
            return False
            

        
        for r in range(rows):
            for c in range(cols):
                if board[r][c]==word[0]:
                    res = backtrack(r,c,0)
                    if res:
                        return True
        
        return False
        



        