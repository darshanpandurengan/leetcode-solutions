class Solution(object):
    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        res = []
        potions.sort() 
        m = len(potions)
        for spell in spells : 
            low = 0 
            high = m 
            while low < high  : 
                mid = (low + high ) // 2 
                if potions[mid] * spell < success : 
                    low  = mid + 1
                else : 
                    high = mid 
            res.append(m - low)
        return res 