class Solution:
    def allCharactersSame (self, s):
        count=1
        for i in range(len(s)-1):
            if s[i]==s[i+1]:
                count+=1
        if count==len(s):
            return True
        else:
            return False