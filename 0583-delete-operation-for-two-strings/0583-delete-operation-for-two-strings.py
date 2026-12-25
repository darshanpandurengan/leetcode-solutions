class Solution(object):
    def minDistance(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: int
        """
        row , col = len(word1) + 1 , len(word2) + 1 
        dp = [ [0] * col for _ in range(row) ] 
        for r in range(row - 1) : 
            for c in range(col - 1) : 
                if word1[r] == word2[c] : 
                    dp[r + 1 ][c + 1] = dp[r][c] + 1 
                else : 
                    dp[r + 1 ][c + 1] = max(dp[r + 1 ][c] , dp[r ][c + 1])
        return row + col - 2 - 2 * dp[row - 1][col - 1]