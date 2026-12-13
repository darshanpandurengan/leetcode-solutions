class Solution(object):
    def longestGoodSubsequence(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c = 0 
        for i in range(0 , len(nums) , 2) : 
            c += 1 
        return c 