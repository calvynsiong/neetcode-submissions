class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minP = prices[0]

        for i in range(1, len(prices)):
            minP = min(prices[i],minP)
            profit = max(profit,prices[i]-minP)
        
        return profit
































        # profit = 0
        # minimum = prices[0]


        # for p in prices:
        #     profit = max(profit, p - minimum)
        #     minimum = min(minimum, p)

        # return profit
        