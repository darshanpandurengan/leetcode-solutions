class Solution(object):
    def countConsistent(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums) 
        res = n 
        
        for i in range(n - 1) : 

            min_value = nums[i] 
            and_value = nums[i]

            for j in range(i + 1 , n ) : 

                min_value = min(min_value , nums[j]) 
                and_value = and_value & nums[j] 

                if min_value == and_value : 
                    res += 1 

        return res