class Solution:
	def isSame(self, s):
		string=""
		number=""
		num="0123456789"
		for i in s:
		    if i in num:
		        number+=i
		    else:
		        string+=i
		if len(string)==int(number):
		    return 1
		else:
		    return 0
		  
		        