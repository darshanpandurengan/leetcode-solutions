class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()
        for idx , num in enumerate(nums) : 
            if num < 0 : 
                nums[idx] = -nums[idx] 
                k -= 1
                prev_neg_idx = idx
            elif num == 0 : 
                k = 0 
            if k == 0 : 
                break
        if k % 2 == 1 :
            nums.sort() 
            nums[0] = -nums[0]             
        return sum(nums) 