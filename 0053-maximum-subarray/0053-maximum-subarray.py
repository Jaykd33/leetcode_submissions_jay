class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxi=float('-inf')
        n=len(nums)
        total=0
        for i in nums:
            total+=i
            maxi=max(maxi,total)
            if total<0:
                total=0
        return maxi

        