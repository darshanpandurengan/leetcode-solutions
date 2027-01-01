class Solution(object):
    def removeAnagrams(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        res = []
        prev = None 
        for word in words : 
            s = tuple(sorted(word)) 
            if prev == s : 
                continue 
            else : 
                res.append(word)
            prev = s 
        return res 
