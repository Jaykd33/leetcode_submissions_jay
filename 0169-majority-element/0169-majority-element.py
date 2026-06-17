class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        nums.sort()
        m=0
        unique=nums[0]
        for i in range(n):
            if nums[i]==unique:
                m+=1 
            else:
                if m>n/2:
                    return unique
                unique=nums[i]
                m=1
        if m>n/2:
            return unique
            





