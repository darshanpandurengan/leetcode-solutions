class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """
        freq = {} 
        for ch in s : 
            key = ord(ch) - ord("a") 
            if key not in freq : 
                freq[key] = 1 
            else : 
                freq[key] += 1 
        return len(set(freq.values())) == 1 