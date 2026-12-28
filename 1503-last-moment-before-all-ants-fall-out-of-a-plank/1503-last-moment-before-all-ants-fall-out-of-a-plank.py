class Solution(object):
    def getLastMoment(self, n, left, right):
        """
        :type n: int
        :type left: List[int]
        :type right: List[int]
        :rtype: int
        """
        res = 0 
        for ant in left : 
            falling_time = ant 
            if falling_time > res : 
                res = falling_time 
        for ant in right : 
            falling_time = n - ant 
            if falling_time > res : 
                res = falling_time 
        return res 