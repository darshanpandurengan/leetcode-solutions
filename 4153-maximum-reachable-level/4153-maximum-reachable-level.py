class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        while t : 
            if x >= 100 : 
                return 100 
            if x < 70 : 
                t -= fastRate 
            else : 
                t -= slowRate 
            
            if t < 0 : 
                break 
            x += 1 
        return x 