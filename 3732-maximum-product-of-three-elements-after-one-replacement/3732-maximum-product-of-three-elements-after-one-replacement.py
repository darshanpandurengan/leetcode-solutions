class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort() 
        a = nums[-1]
        b = nums[-2]
        c = nums[0] 
        d = nums[1] 
        max_value = [a * b , a * c , a * d , b * c , b * d , c * d] 
        res = 0 
        for num in max_value :
            res = max(res , num * (10 ** 5) , -num * 10 ** 5)
        return res
