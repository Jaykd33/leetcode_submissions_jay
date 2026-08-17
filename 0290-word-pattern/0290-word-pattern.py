class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        a={}
        b={}
        s=s.split()
        if len(pattern)!=len(s):
            return False
        for i,j in zip(pattern,s):
            if i in a and a[i]!=j:
                return False
            elif j in b and b[j]!=i:
                return False
            a[i]=j
            b[j]=i
        return True
