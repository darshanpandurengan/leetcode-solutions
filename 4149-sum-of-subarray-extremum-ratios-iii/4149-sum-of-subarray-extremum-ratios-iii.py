class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = 0 
        prev = nums[0]
        c = 1 
        for i in range(1 , len(nums)) : 
            if prev == nums[i] : 
                c += 1 
            else : 
                res += c * (c + 1) // 2 
                c = 1 
                prev = nums[i] 
        return res + c * (c + 1) // 2 