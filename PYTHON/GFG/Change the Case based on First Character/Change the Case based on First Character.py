class Solution:
    def modify(self, s):
        if s[0] == s[0].lower():
            return s.lower()
        else:
            return s.upper()