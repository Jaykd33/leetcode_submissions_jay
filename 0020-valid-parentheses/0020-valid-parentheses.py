class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        val={')':'(',']':'[','}':'{'}
        st=[]
        for i in s:
            if i not in val:
                st.append(i)
            elif not st or st[-1]!=val[i]:
                return False
            else:
                st.pop()
        return not st