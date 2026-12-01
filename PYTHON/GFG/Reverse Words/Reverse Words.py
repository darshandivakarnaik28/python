class Solution:
    def reverseWords(self, s):
        res=""
        s1=s.split(".")
        words=[word for word in s1 if word]
        return ".".join(words[::-1])