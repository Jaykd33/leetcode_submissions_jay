class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        a=len(digits)
        if digits[a-1]<9:
            digits[a-1]=digits[a-1]+1
    
        else:
            i=a-1
            while digits[i]>8 and i>0:
                digits[i]=0
                i-=1
            if digits[i]>8:
                digits[i]=1
                digits.append(0)
            else:
                digits[i]=digits[i]+1
        return digits
            
