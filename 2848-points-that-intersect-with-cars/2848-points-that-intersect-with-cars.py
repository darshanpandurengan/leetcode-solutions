class Solution(object):
    def numberOfPoints(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: int
        """
        covered = set() 
        for start , end in nums : 
            covered.update(range(start , end + 1)) 
        return len(covered)