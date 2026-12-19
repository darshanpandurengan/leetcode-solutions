class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i = 0 
        n = len(s)
        for word in words :
            m = len(word)
            if i == n : 
                return True
            elif i + m > n : 
                return False
            if s[i : i + m] != word :
                return False 
            else : 
                i += m 
        return i == n 