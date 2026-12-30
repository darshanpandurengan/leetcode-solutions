class Solution(object):
    def isSubstringPresent(self, s):
        """
        :type s: str
        :rtype: bool
        """
        reverse = s[::-1] 
        for i in range(len(s) - 1) : 
            ch = s[i : i + 2] 
            if ch in reverse :
                return True 
        return False 