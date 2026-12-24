class Solution(object):
    def reductionOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort() 
        count_of_distinct_before_num = 0 
        freq = {} 
        for num in nums : 
            if num not in freq : 
                freq[num] = count_of_distinct_before_num 
                count_of_distinct_before_num += 1 
        res = 0 
        for num in nums : 
            res += freq[num] 
        return res 