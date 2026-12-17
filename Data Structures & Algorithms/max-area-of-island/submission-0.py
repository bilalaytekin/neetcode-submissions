class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        
        def visit(root):
            nonlocal directions, m, n, count
            
            x, y = root
            if not(0 <= x < m and 0 <= y < n) or not grid[x][y]:
                return
            
            grid[x][y] = 0
            count += 1
            
            for direction in directions:
                visit((x+direction[0], y+direction[1]))
        
        max_area, count = 0, 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    tmp = count
                    visit((i, j))
                    max_area = max(
                        count-tmp,
                        max_area
                    )
        
        return max_area