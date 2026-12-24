class Solution(object):
    def countPoints(self, rings):
        """
        :type rings: str
        :rtype: int
        """
        d = {i : [0] * 3 for i in range(10)} 
        index = { 
            "R" : 0 ,
            "G" : 1 , 
            "B" : 2  
        }
        n = len(rings)
        for idx in range(1 , n , 2) : 
            key = int(rings[idx]) 
            ring_colour = rings[idx - 1] 
            d[key][index[ring_colour]] = 1 
        res = 0 
        for value in d.values() : 
            if sum(value) == 3 : 
                res += 1 
        return res 