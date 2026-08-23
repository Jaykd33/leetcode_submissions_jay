class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        if len(s)==0:
            return 0
        a=""
        val=[]
        for i in range(len(s)):
            j=i
            while j<len(s):
                if s[j] not in a:
                    a+=s[j]
                    j+=1
                else:
                    break
            val.append(len(a))
            a=""
        return max(val)
