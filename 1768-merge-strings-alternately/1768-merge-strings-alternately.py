class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        sr=""
        a=len(word1)
        b=len(word2)
        i=0
        while i<min(a,b):
            sr+=word1[i]
            sr+=word2[i]
            i+=1
        if a>b:
            sr+=word1[i:a]
        else:
            sr+=word2[i:b]
        return sr
    
        