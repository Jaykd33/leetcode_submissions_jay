class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        nums.sort()
        a=set(i for i in range(1,len(nums)+1))
        b=set()
        c=[]
        for k in nums:
            if k in b:
                c.append(k)
            else:
                b.add(k)
        for l in a:
            if l not in nums:
                c.append(l)
        return c

            
        