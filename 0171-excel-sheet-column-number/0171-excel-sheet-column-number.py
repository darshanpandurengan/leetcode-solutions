class Solution(object):
    def titleToNumber(self, columnTitle):
        """
        :type columnTitle: str
        :rtype: int
        """
        res = 0 
        n = len(columnTitle) - 1 
        for column in columnTitle : 
            temp = ord(column) - ord("A") + 1 
            res += temp * (26 ** n)
            n -= 1 
        return res 