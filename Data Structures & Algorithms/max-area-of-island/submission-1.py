class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        directions = [[-1, 0], [0, -1], [1, 0], [0, 1]]
        row, col = len(grid), len(grid[0])
        area = 0

        def dfs(r, c):
            if r < 0 or c < 0 or r >= row or c >= col or grid[r][c] == 0:
                return 0
            
            currArea = 1
            grid[r][c] = 0
            for dr, dc in directions:
                currArea += dfs(r + dr, c + dc)
            return currArea
            
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1:
                    area = max(dfs(r, c), area)
                    currArea = 0
        
        return area


