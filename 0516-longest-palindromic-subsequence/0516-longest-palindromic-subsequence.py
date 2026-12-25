class Solution(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s) + 1 
        s_reverse = s[::-1] 
        dp = [ [0] * n  for _ in range(n)] 
        for r in range(n - 1) : 
            for c in range(n - 1) : 
                if s[r] == s_reverse[c] : 
                    dp[r + 1][c + 1] = dp[r][c] + 1 
                else : 
                    dp[r + 1][c + 1] = max(
                        dp[r + 1][c] , 
                        dp[r][c + 1]
                    )
        return dp[n - 1][n - 1]