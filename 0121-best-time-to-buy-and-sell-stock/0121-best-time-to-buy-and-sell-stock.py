class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        profit=0
        j=0
        for i in range(len(prices)):
            j=i+1
            while j<len(prices) and prices[j]>prices[i]:
                profit=max(profit,prices[j]-prices[i])
                j+=1
        return profit