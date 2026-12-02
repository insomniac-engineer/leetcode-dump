class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # TC: O(N)
        # SC: O(N)

        if len(prices) < 2: return 0
        total = 0

        for i in range(len(prices)):
            if i + 1 < len(prices) and prices[i] < prices[i + 1]:
                total += prices[i + 1] - prices[i]
        return total


        # [7,1,5,3,6,4]
        # buy 7, sell 7 -> no profit, buy 7
        # buy 7 sell 1 -> no profit buy 1
        # buy 1 sell 5 -> profit 4, buy 5

        # total = 4 + 3 = 7

        buy = prices[0]

        for sell in prices:
            profit = sell - buy
            if profit > 0:
                total += profit
                buy = sell
                continue
            else:
                buy = min(buy, sell)
        return total