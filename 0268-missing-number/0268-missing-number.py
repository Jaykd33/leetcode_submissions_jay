class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        s1=(n*(n+1))/2
        s2=sum(nums)
        return s1-s2
        