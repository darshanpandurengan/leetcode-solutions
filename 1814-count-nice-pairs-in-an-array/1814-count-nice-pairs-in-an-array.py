class Solution(object):
    def countNicePairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def reverse(num) :
            return int(str(num)[::-1])
        d = {}
        ans = 0 
        for num in nums :
            temp = num - reverse(num)
            if temp not in d :
                d[temp] = 1
            else :
                ans += d[temp]
                d[temp] += 1 
        
        return ans % (10**9 + 7)