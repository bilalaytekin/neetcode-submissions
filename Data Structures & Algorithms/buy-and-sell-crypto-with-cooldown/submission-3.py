class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        buy_at = [0]*(n+2)
        if n == 1:
            return 0
        buy_at[n-2] = prices[-1]-prices[-2] if prices[-1] > prices[-2] else 0
        if n == 2:
            return buy_at[n-2]
        max_profit = 0
        for i in range(n-3, -1, -1):
            for j in range(i+1, n):
                buy_at[i] = max(
                    buy_at[j],
                    prices[j]-prices[i]+buy_at[j+2],
                    buy_at[i]
                )
            max_profit = max(buy_at[i], max_profit)
        print(buy_at)
        return max_profit