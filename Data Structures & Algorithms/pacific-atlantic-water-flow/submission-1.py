class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        for row in heights:
            print(row)
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        m, n = len(heights), len(heights[0])
        pacific = [[False for _ in range(n)] for _ in range(m)]
        atlantic = [[False for _ in range(n)] for _ in range(m)]
        pacific_queue = deque()
        atlantic_queue = deque()
        for j in range(n):
            pacific[0][j] = True
            pacific_queue.append((0, j))
            atlantic[m-1][j] = True
            atlantic_queue.append((m-1, j))
        for i in range(1, m):
            pacific[i][0] = True
            pacific_queue.append((i, 0))
            atlantic[m-1-i][n-1] = True
            atlantic_queue.append((m-1-i, n-1))

        def exploreOcean(can_go, queue):
            while queue:
                x, y = queue.popleft()
                for (dx, dy) in directions:
                    if 0 <= x+dx < m and 0 <= y+dy < n and heights[x+dx][y+dy] >= heights[x][y] and not can_go[x+dx][y+dy]:
                        can_go[x+dx][y+dy] = True
                        queue.append((x+dx, y+dy))
            return can_go
        
        pacific = exploreOcean(pacific, pacific_queue)
        atlantic = exploreOcean(atlantic, atlantic_queue)
        connects_oceans = []
        for i in range(m):
            for j in range(n):
                if pacific[i][j] and atlantic[i][j]:
                    connects_oceans.append([i, j])
        return connects_oceans