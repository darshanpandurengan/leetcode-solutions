class Solution(object):
    def countBadPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq = {} 
        n = len(nums) 
        totalPair = n * (n - 1) // 2 
        goodPair = 0
        for idx , num in enumerate(nums) : 
            key = num - idx 
            if key not in freq : 
                freq[key] = 1 
            else : 
                goodPair += freq[key]
                freq[key] += 1 
        return totalPair - goodPair