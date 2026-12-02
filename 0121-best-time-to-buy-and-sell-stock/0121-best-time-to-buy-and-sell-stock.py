class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # SC: O(1)
        # TC: O(N)
        if len(prices) < 2: return 0

        min_buy = prices[0]
        profit = 0
        for price in prices:
            min_buy = min(min_buy, price)
            profit = max(profit, price - min_buy)
        return profit