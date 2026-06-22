class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """

        i=0
        while i<=x:
            if i*i==x:
                return i
            elif i*i>x:
                return i-1
            i+=1            
