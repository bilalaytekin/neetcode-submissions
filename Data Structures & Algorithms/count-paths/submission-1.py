class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ways = [[0 for _ in range(n+1)] for _ in range(m+1)]
        ways[m][n] = 1
        def explore(x, y):
            if x > m or y > n:
                return 0
            if ways[x][y]:
                return ways[x][y]
            ways[x][y] = explore(x, y+1) + explore(x+1, y)
            return ways[x][y]
        return explore(1, 1)