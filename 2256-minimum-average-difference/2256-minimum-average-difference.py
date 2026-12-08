class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        t = sum(nums) 
        res = -1
        prev = 0  
        min_value = float("inf")
        n = len(nums) 
        for idx , num in enumerate(nums) : 
            t -= num
            prev += num
            a = prev // (idx + 1)
            b = None
            if n == idx + 1 :
                b = 0
            else :
                b = t // (n - idx - 1)
            temp = None
            if b != 0 : 
                temp = abs(a - b)
            else :
                temp = abs(a)
            if temp < min_value :
                min_value = temp
                res = idx
        return res