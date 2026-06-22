class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        order=0
        i=0
        j=0
        while j<len(t) and i<len(s):
            if s[i]==t[j]:
                order+=1
                i+=1
            j+=1
        if order==len(s):
            return True
        else:
            return False



        
