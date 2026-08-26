class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        profit=0
        buy=prices[0]
        sell=0
        for i in prices:
            if i<=buy:
                buy=i
            elif i-buy>profit:
                profit=i-buy
        return profit