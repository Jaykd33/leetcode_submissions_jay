class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        low_buy=prices[0]
        profit=0
        a=len(prices)
        for i in range(1,a):
            if prices[i]<low_buy:
                low_buy=prices[i]
            else:
                profit=max(profit,prices[i]-low_buy)
        return profit

                