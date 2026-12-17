class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        total_cost = [0]*n
        total_cost[n-1] = cost[n-1]
        if n == 1:
            return total_cost[0]
        total_cost[n-2] = cost[n-2]
        for i in range(n-3, -1, -1):
            total_cost[i] = cost[i] + min(
                total_cost[i+1],
                total_cost[i+2]
            )
        return min(total_cost[0], total_cost[1])