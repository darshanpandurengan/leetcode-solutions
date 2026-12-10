class Solution(object):
    def judgeSquareSum(self, c):
        """
        :type c: int
        :rtype: bool
        """
        n = int(c ** 0.5) 
        low = 0
        high = n 
        while low <= high :
            temp = low * low + high * high 
            if temp == c :
                return True 
            elif temp < c : 
                low += 1 
            else : 
                high -= 1 
        return False 
