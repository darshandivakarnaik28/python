class Solution:
    def merge(self, s1, s2):
        res=""
        length=min(len(s1),len(s2))
        for i in range(length):
            res+=s1[i]+s2[i]
        maxi=max(s1,s2,key=len)
        if i != len(maxi)-1:
            res+=maxi[i+1:]
        return res