class Solution(object):
    def findMinArrowShots(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        points.sort(key=lambda x : x[1]) 
        prev_end = float("-inf") 
        count = 0 
        for start , end in points : 
            if start > prev_end : 
                count += 1 
                prev_end = end 
        return count 