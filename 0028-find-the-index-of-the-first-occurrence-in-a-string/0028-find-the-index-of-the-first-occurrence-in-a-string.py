class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        i=0
        m=len(haystack)
        n=len(needle)
        while i<m-n+1:
            if haystack[i:i+n]==needle:
                return i
            else:
                i+=1
        if i>m-n:
            return -1


