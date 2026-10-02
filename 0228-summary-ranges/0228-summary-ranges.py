class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        i=0
        j=i+1
        ret=[]
        if not nums:
            return ret
        while j<len(nums):
            if nums[j]-nums[j-1]!=1:
                if i==j-1:
                    ret.append(str(nums[i]))
                else:
                    ret.append(f"{nums[i]}->{nums[j-1]}")
                i=j
            j+=1
        if i==j-1:
            ret.append(str(nums[i]))
        else:
            ret.append(f"{nums[i]}->{nums[j-1]}")
        return ret        