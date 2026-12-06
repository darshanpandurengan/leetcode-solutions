class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        for i in range(k) :
            modified = nums[:]
            for j in range(len(nums)) : 
                if j > 0 and nums[j] > nums[j - 1] : 
                    modified[j] += 1 
                if j < len(nums) - 1 and nums[j] <= nums[j + 1] : 
                    modified[j] -= 1
            nums = modified
        return nums