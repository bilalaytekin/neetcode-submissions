class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)

        two_above = cost[n-1]
        if n == 1:
            return two_above

        one_above = cost[n-2]

        for i in range(n-3, -1, -1):
            temp = one_above
            one_above = cost[i] + min(one_above, two_above)
            two_above = temp

        return min(one_above, two_above)