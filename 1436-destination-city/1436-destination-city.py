class Solution(object):
    def destCity(self, paths):
        """
        :type paths: List[List[str]]
        :rtype: str
        """
        d = {} 
        for s , dest in paths :
            if s not in d : 
                d[s] = 0 
            d[s] += 1 
            if dest not in d : 
                d[dest] = 0
            d[dest] -= 1 
        for key , value in d.items() : 
            if value == -1 : 
                return key 