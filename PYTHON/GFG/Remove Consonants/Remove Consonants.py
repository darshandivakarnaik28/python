class Solution:
    def remConsonants(self, s):
        vowel="aeiouAEIOU"
        result=""
        for i in s:
            if i in vowel:
                result+=i
        return result
                