class Solution:
    def count (self,s):
        up=0
        lo=0
        no=0
        sp=0
        res=[]
        for ch in s:
            if 'A'<=ch<='Z':
                up+=1
            elif 'a'<=ch<='z':
                lo+=1
            elif '0'<=ch<='9':
                no+=1
            else:
                sp+=1
            
        return [up,lo,no,sp]