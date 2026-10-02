class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        ws=set()
        i=0
        for j in range(len(nums)):
            if abs(j-i)>k:
                ws.remove(nums[i])
                i+=1
            if nums[j] in ws:
                return True
            else:
                ws.add(nums[j])
        return False