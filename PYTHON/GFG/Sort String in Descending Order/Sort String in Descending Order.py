class Solution:
    def reverseSort(self, s):
        desc_s = "".join(sorted(s, key=ord, reverse=True))
        return desc_s