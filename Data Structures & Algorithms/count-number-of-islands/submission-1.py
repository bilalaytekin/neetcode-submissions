class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        
        def visit(root):
            nonlocal directions, m, n
            
            x, y = root
            if not(0 <= x < m and 0 <= y < n) or grid[x][y] == '0':
                return
            
            grid[x][y] = '0'
            
            for direction in directions:
                visit((x+direction[0], y+direction[1]))
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    count += 1
                    visit((i, j))
        return count