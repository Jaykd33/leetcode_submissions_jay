class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        a=""
        for i in s:
            if i.isalnum():
                a+=i
        l=len(a)-1
        for k in range(len(a)//2):
            if a[k]!=a[l]:
                return False
            l-=1
        return True

             