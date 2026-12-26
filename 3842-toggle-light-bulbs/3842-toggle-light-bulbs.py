class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        freq = [0] * 100 
        res = [] 
        for bulb in bulbs : 
            freq[bulb - 1] = 1 - freq[bulb - 1] 
        for idx , num in enumerate(freq) : 
            if num : 
                res.append(idx + 1)
        return res 
        