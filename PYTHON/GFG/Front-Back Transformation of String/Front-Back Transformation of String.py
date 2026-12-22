class Solution:
    def transformString(self, s):
        out = ""
        for ch in s:
            if ch.isupper():
                letter = chr(155 - ord(ch))
                out += letter
            elif ch.islower():
                letter = chr(219 - ord(ch))
                out += letter
            else:
                out += ch  
        return out
