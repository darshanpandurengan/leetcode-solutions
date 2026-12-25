class Solution(object):
    def minimumDeleteSum(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: int
        """
        m , n = len(s1) + 1 ,  len(s2) + 1 
        s1_ascii_value = s2_ascii_value = 0 
        for ch in s1 : 
            s1_ascii_value += ord(ch) 
        for ch in s2 : 
            s2_ascii_value += ord(ch)
        dp = [ [0] * n for _ in range(m)] 
        for r in range(m - 1) : 
            for c in range(n - 1) : 
                if s1[r] == s2[c] : 
                    dp[r + 1][c + 1] = dp[r][c] + ord(s1[r]) 
                else : 
                    dp[r + 1][c + 1] = max(dp[r][c + 1] , dp[r + 1][c])
                
        return s1_ascii_value + s2_ascii_value - 2 * dp[m - 1][n - 1]
 