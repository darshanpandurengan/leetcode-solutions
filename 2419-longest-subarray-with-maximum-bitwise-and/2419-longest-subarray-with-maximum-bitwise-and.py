class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mx = max(nums) 
        max_length = 0 
        curr_length = 0 
        for num in nums : 
            if num == mx : 
                curr_length += 1 
            else : 
                curr_length = 0 
            if curr_length > max_length : 
                max_length = curr_length 
        return max_length 