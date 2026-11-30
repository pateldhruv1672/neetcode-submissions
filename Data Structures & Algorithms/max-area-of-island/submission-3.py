class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirs = [(0,1),(1,0),(-1,0),(0,-1)]
        max_area = 0
        rows = len(grid)
        cols = len(grid[0])
        vis = [[0 for _ in range(cols)] for _ in range(rows)]

        def dfs(row,col):
            nonlocal max_area
            if row<0 or row>=rows or col<0 or col>=cols:
                return 0
            #print(row, col)
            if vis[row][col]==1 or grid[row][col]==0:

                return 0
            vis[row][col] =1
            area =1
            
            for dr,dc in dirs:
                nr = row+dr
                nc = col+dc
                area+=dfs(nr,nc)
            
            return area


        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1 and vis[r][c]!=1:
                    max_area = max(max_area, dfs(r,c))
        
        return max_area

        