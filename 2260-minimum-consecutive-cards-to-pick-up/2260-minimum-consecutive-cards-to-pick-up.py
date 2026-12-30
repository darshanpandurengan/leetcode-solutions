class Solution(object):
    def minimumCardPickup(self, cards):
        """
        :type cards: List[int]
        :rtype: int
        """
        res = float("inf") 
        d = {} 
        for idx , key in enumerate(cards) : 
            if key not in d : 
                d[key] = idx 
            else : 
                curr_length = idx - d[key] + 1 
                if curr_length < res : 
                    res = curr_length
                d[key] = idx 

        return -1 if res == float("inf") else res 