class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        a={}
        b={}
        if len(s)!=len(t):
            return False
        for i in s:
            if i not in a:
                a[i]=1
            else:
                a[i]+=1
                
        for j in t:
            if j not in b:
                b[j]=1
            else:
                b[j]+=1

        for i in a:
            if i not in b:
                return False
            elif a[i]!=b[i]:
                return False
        return True