class Solution(object):
    def maxOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        res = 0 
        d = {} 
        for num in nums : 
            target = k - num 
            if target in d : 
                res += 1 
                d[target] -= 1
                if d[target] == 0 : 
                    del d[target]
            else : 
                if num not in d : 
                    d[num] = 1
                else : 
                    d[num] += 1 
        return res 
        