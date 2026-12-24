class Solution(object):
    def maxSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def max_digit(num) : 
            res = 0 
            while num : 
                digit = num % 10 
                if digit > res : 
                    res = digit 
                num = num // 10 
            return res
        d = { i : [] for i in range(10)} 
        for num in nums : 
            idx = max_digit(num) 
            d[idx].append(num) 
        max_sum_pair = -1 
        for value in d.values() : 
            if len(value) < 2 : 
                continue 
            s = sorted(value) 
            current_sum_pair = s[-1] + s[-2] 
            if current_sum_pair > max_sum_pair : 
                max_sum_pair = current_sum_pair 
        return max_sum_pair