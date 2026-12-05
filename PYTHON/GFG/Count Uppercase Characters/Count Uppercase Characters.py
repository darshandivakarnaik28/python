class Solution:
    def countCamelCase(self, s: str) -> int:
        count=0
        for ch in s:
            if 'A'<=ch<='Z':
                count+=1
        return count