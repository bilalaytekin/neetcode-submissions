class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        needed_coins = [amount+1]*(amount+1)
        needed_coins[0] = 0

        for i in range(0, amount):
            for coin in coins:
                if i + coin <= amount:
                    needed_coins[i + coin] = min(
                        needed_coins[i] + 1,
                        needed_coins[i+coin]
                        )
        return needed_coins[amount] if needed_coins[amount] <= amount else -1