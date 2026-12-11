class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit = 0
        minimum = prices[0]


        for p in prices:
            minimum = min(minimum, p)
            maxProfit = p - minimum
            if maxProfit > profit:
                profit = maxProfit


        return profit
        