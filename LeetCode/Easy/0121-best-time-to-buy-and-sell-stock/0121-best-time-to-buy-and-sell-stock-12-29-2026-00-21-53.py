class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cost = prices[0]
        profit=0

        for i in prices:
            profit = max(profit, i-cost)
            cost = min(cost, i)

        return profit