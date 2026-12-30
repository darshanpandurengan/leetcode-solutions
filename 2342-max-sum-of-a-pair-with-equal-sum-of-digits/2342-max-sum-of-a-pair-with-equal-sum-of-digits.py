class Solution(object):
    def maximumSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def digitSum(num) : 
            ans = 0 
            while num : 
                digit = num % 10 
                ans += digit 
                num = num // 10 
            return ans 
        freq = {}
        res = -1
        nums.sort() 
        for num in nums : 
            key = digitSum(num) 
            if key not in freq : 
                freq[key] = [] 
            freq[key].append(num) 
        for value in freq.values() : 
            if len(value) > 1  : 
                temp = value[-1] + value[-2]
                if temp > res : 
                    res = temp 
        return res 
            