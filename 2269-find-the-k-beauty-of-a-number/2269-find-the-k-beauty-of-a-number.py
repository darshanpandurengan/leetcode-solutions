class Solution(object):
    def divisorSubstrings(self, num, k):
        """
        :type num: int
        :type k: int
        :rtype: int
        """
        num = str(num)
        res = 0 
        s = "" 
        l = 0 
        for r in range(len(num)) : 
            s += num[r] 
            if r - l + 1 > k :
                s = s[1 : ]
                l += 1 
            if r - l + 1 == k :
                n = int(s) 
                if n != 0 and int(num) % n == 0 :
                    res += 1 
        return res