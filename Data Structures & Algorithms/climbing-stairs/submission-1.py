class Solution:
    def climbStairs(self, n: int) -> int:
        ways = [0]*n
        ways[n-1] = 1
        if n == 1:
            return ways[0]
        ways[n-2] = 2
        for i in range(n - 3, -1, -1):
            ways[i] = ways[i + 1] + ways[i + 2]
        return ways[0]