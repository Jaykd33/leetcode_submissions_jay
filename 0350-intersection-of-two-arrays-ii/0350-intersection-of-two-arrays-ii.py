class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        lr=[]
        for i in nums1:
            if i not in lr:
                for j in range(min(nums1.count(i),nums2.count(i))):
                    lr.append(i)
        return lr
        