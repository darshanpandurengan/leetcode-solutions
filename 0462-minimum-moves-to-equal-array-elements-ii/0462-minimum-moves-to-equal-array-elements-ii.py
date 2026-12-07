class Solution(object):
    def minMoves2(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = 0 
        nums.sort() 
        middle = nums[len(nums) // 2] 
        for num in nums : 
            res += abs(num - middle)
        return res