class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        d={}
        e={}
        for i in magazine:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for j in ransomNote:
            if j in e:
                e[j]+=1
            else:
                e[j]=1

        for key in e:
            if key not in d:
                return False
            elif d[key]<e[key]:
                return False
        return True

        