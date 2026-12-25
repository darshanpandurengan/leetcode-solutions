class Solution(object):
    def longestCommonSubsequence(self, text1, text2):
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """
        row , col = len(text1) + 1 , len(text2) + 1 
        dp = [ [0] * col for _ in range(row) ] 
        for r in range(row - 1) : 
            for c in range(col - 1) : 
                if text1[r] == text2[c] : 
                    dp[r + 1 ][c + 1] = dp[r][c] + 1 
                else : 
                    dp[r + 1 ][c + 1] = max(dp[r + 1 ][c] , dp[r ][c + 1])
        return dp[row - 1][col - 1]