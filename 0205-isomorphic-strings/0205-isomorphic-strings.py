class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        sd={}
        td={}
        for i,j in zip(s,t):
            if i not in sd and j not in td:
                sd[i]=j
                td[j]=i
            elif i in sd and j in td: 
                if sd[i]!=j or td[j]!=i:
                    return False
            else:
                return False
        return True

