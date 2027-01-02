class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        digits = [False] * 10 
        for ch in s :
            if ch.isdigit() : 
                idx = ord(ch) - ord("0") 
                digits[idx] = True 
        islargest = False 
        for i in range(9 , -1 , -1) : 
            if digits[i] :
                if islargest : 
                    return i 
                else :
                    islargest = True 
        return -1