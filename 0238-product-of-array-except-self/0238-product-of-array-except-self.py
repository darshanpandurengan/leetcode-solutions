class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res = [] 
        product_except_zeros = 1 
        zeros_count = nums.count(0) 
        for num in nums : 
            if num != 0 : 
                product_except_zeros *= num 
        for num in nums : 
            if num != 0 :
                if zeros_count : 
                    res.append(0) 
                else : 
                    temp = product_except_zeros // num 
                    res.append(temp) 
            else : 
                if zeros_count == 1 : 
                    res.append(product_except_zeros)
                else : 
                    res.append(0)
        return res 
                    
