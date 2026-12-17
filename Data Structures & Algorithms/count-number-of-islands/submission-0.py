class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        grid = [
            [ord(s)-ord('0') for s in row]
            for row in grid
            ]
        visited = [[0 for _ in grid[0]] for _ in grid]
       
        m, n = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        
        def visit(root):
            nonlocal directions, visited, m, n
            
            x, y = root
            if not(0 <= x < m and 0 <= y < n) or visited[x][y] or not grid[x][y]:
                return
            
            visited[x][y] = 1
            
            for direction in directions:
                visit((x+direction[0], y+direction[1]))
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] and not visited[i][j]:
                    count += 1
                    visit((i, j))
        return count