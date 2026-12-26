class Solution(object):
    def minSubsequence(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        totalSum = sum(nums) 
        nums.sort(reverse = True) 
        n = len(nums) 
        prefix_sum = 0 
        idx = 0 
        for idx , num in enumerate(nums) :
            prefix_sum += num
            totalSum -= num 
            if prefix_sum > totalSum : 
                break 
        return nums[ : idx + 1]

