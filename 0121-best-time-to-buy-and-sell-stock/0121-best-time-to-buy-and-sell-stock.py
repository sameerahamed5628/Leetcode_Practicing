class Solution(object):
    def maxProfit(self, prices):
        buy=prices[0]
        profit=0
        for sell in prices:
            if sell<buy:
                buy=sell
            if sell-buy>profit:
                profit=sell-buy
        return profit
