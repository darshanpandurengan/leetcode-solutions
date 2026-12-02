class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort() 
        n = len(nums)
        res = []
        for i in range(n) : 
            left = i + 1 
            right = n - 1 
            while left < right : 
                if nums[i] + nums[left] + nums[right] == 0 : 
                    temp = [nums[i] , nums[left] , nums[right]]
                    if temp not in res : 
                        res.append(temp) 
                    left += 1
                    right -= 1 
                elif nums[i] + nums[left] + nums[right] <  0 : 
                    left += 1 
                else : 
                    right -= 1 
        return res