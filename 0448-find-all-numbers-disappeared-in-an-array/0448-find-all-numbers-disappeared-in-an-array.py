class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort()
        a=set(nums)
        l=[]
        for i in range(1,len(nums)+1):
            if i not in a:
                l.append(i)
        return l
  

        