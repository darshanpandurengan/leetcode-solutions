class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = [0] * 26 
        for ch in s : 
            freq[ord(ch) - ord("a")] += 1 
        distinct_characters = 0
        for num in freq : 
            if num > 0 : 
                distinct_characters += 1 
        if distinct_characters <= k : 
            return 0 
        deletions = 0 
        freq.sort() 
        k = distinct_characters - k 
        for num in freq : 
            if num > 0 : 
                deletions += num 
                k -= 1 
            if k == 0 : 
                return deletions 
        return deletions