class Solution(object):
    def calculateScore(self, word, chars, limits):
        """
        :type word: str
        :type chars: str
        :type limits: List[int]
        :rtype: int
        """
        n = len(chars) 
        d = {} 
        for i in range(n) : 
            d[chars[i]] = limits[i] 
        res = 0  
        for ch in word : 
            if ch in d and d[ch] > 0 : 
                res += 1 
                d[ch] -= 1 
        return res