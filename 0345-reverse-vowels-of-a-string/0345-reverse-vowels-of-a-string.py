class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels=('a','A', 'e','E', 'i', 'I','o','O', 'u','U')
        t=list(s)
        n=len(s)
        i=0
        j=n-1
        while i<j:
            if t[i] in vowels and t[j] in vowels:
                t[i],t[j]=t[j],t[i]
                i+=1
                j-=1
            elif t[j] not in vowels:
                j-=1
            elif t[i] not in vowels:
                i+=1
            else:
                i+=1
                j-=1
        return "".join(t)
        