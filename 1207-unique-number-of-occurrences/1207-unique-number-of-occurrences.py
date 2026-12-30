class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        freq = {} 
        c = 0
        for num in arr : 
            if num in freq : 
                freq[num] += 1
            else : 
                freq[num] = 1 
                c += 1 
        return len(set(freq.values())) == c 