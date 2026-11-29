class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        res = 0 
        k = 3 # fixed length 
        l =  0 
        seen = set() 
        for r in range(len(s)) : 
            while s[r] in seen :
                seen.remove(s[l]) 
                l += 1 
            seen.add(s[r]) 
            if r - l + 1 > k :
                seen.remove(s[l])
                l += 1 
            if r - l + 1 == k :
                res += 1 
        return res 