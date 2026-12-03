class Solution(object):
    def assignUmbrella(self, rain):
        """
        :type rain: List[int]
        :rtype: List[str]
        """
        res = [] 
        freq = {
            "Alice" : 0 , 
            "Bob"   : 0 
        }

        for i in range(len(rain) - 1) : 
            if rain[i] == 0 : 
                res.append("None") 
            else : 
                if rain[i + 1] == 0 : 
                    res.append("Bob") 
                    freq["Bob"] += 1 
                else : 
                    if freq["Alice"] > freq["Bob"] : 
                        res.append("Bob") 
                        freq["Bob"] += 1 
                    else : 
                        res.append("Alice") 
                        freq["Alice"] += 1
        if rain[len(rain) - 1] == 0 : 
            res.append("None") 
        else : 
            res.append("Bob") 
        return res