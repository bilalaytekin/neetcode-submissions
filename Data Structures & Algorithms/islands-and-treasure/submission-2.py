class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2**31-1
        m, n = len(grid), len(grid[0])
        
        queue = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue.append((i, j))

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        while queue:
            (x, y) = queue.popleft()
            for (dx, dy) in directions:
                if 0 <= x+dx < m and 0 <= y+dy < n and grid[x+dx][y+dy] == INF:
                    queue.append((x+dx, y+dy))
                    grid[x+dx][y+dy] = grid[x][y]+1