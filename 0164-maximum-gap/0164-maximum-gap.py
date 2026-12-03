class Solution(object):
    def maximumGap(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums) 
        if n < 2 : 
            return 0 
        nums.sort() 
        res = 0 
        for i in range(n - 1) : 
            res = max(res , nums[i + 1] - nums[i]) 
        return res