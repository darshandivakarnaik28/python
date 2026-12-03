class Solution:

    def isGoodOrBad(self, s: str) -> bool:
        vowels='aeiou'
        v=0
        c=0
        for ch in s:
            if ch in vowels:
                v+=1
                c=0
            elif ch=='?':
                v+=1
                c+=1
            else:
                c+=1
                v=0
            if c>3 or v>5:
                return False
        return True
            