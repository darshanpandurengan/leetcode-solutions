class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq = {}
        for ch in arr : 
            if ch in freq : 
                freq[ch] += 1 
            else : 
                freq[ch] = 1 
        for ch in arr :
            if freq[ch]== 1 : 
                k -= 1
            if k == 0 : 
                return ch 
        return ""