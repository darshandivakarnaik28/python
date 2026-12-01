class Solution:
	def removeDuplicates(self, s):
	    dup=[]
	    res=""
	    for i in s:
	        if i not in dup:
	            res+=i
	            dup.append(i)
	    return res
	   
	            