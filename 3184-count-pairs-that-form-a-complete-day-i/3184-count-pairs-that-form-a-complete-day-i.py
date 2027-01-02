class Solution(object):
    def countCompleteDayPairs(self, hours):
        """
        :type hours: List[int]
        :rtype: int
        """
        d = {} 
        res = 0 
        for h in hours : 
            key = h % 24 
            required = (24 - key) % 24 
            if required in d:
                res += d[required]
            if key in d:
                d[key] += 1
            else:
                d[key] = 1
        return res