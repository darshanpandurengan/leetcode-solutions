class Solution(object):
    def maxLengthBetweenEqualCharacters(self, s):
        """
        :type s: str
        :rtype: int
        """
        first = {} 
        last = {} 
        for idx , ch in enumerate(s) :
            if ch not in first : 
                first[ch] = idx
            last[ch] = idx 
        res = -1 
        for key in first : 
            length = last[key] - first[key] - 1 
            res = max(res , length) 
        return res 