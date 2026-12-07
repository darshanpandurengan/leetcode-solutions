class Solution(object):
    def digitSum(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        while len(s) > k : 
            m = len(s) 
            count = m // k 
            rem = m % k 
            temp = ""
            total = 0 
            for i in range(k * count) :
                total += int(s[i])  
                if (i + 1) % k == 0 : 
                    temp += str(total)
                    total = 0               
            if rem != 0 : 
                for ch in s[k * count : ] : 
                    total += int(ch) 
                temp += str(total)
            s = temp 
        return s 