class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = sum(sum(i == 1 for i in row) for row in grid)

        queue = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i, j))

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        minute = 0
        while True:
            if fresh == 0:
                return minute
            if len(queue) == 0:
                return -1
            new_queue = deque()
            print(queue)
            while queue:
                (x, y) = queue.popleft()
                for (dx, dy) in directions:
                    if 0 <= x+dx < m and 0 <= y+dy < n and grid[x+dx][y+dy] == 1:
                        fresh -= 1
                        new_queue.append((x+dx, y+dy))
                        grid[x+dx][y+dy] = 2
            queue = new_queue
            minute += 1