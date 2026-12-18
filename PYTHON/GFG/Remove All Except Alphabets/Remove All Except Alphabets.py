class Solution:
    def removeChars(self, s: str) -> str:
        res=""
        for ch in s:
            if ch.isalpha():
                res+=ch
        return res