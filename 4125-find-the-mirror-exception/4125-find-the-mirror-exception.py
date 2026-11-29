class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """ 
        seen = set(nums) 
        for num in nums :
            if int(str(num)[::-1]) not in seen :
                return num 
        return -1 