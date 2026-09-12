class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=bin(n)
        ob=0
        for i in a:
            if i=='1':
                ob+=1
        return ob        
