class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==0:
            return 0,[]
        else:
            k=1
            unique=nums[0]
            i=0
            j=0
            while i<len(nums) and j<len(nums):
                if nums[i]==unique:
                    i+=1
                else:
                    k+=1
                    j+=1
                    unique=nums[i]
                    nums[j]=nums[i]
            return k
            return nums



            

        