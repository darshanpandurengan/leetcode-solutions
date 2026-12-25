class Solution(object):
    def minFallingPathSum(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: int
        """
        row , col = len(matrix) , len(matrix[0]) 
        dp = [ [0] * col for _ in range(col)] 
        for c in range(col) : 
            dp[0][c] = matrix[0][c] 
        for r in range(1 , row) : 
            for c in range(col) : 
                if c == 0 : 
                    dp[r][c] = matrix[r][c] + min(
                        dp[r - 1][c] , 
                        dp[r - 1][c + 1]
                    )
                elif c == row - 1 : 
                    dp[r][c] = matrix[r][c] + min( 
                        dp[r - 1][c] , 
                        dp[r - 1][c - 1]
                    )
                else : 
                    dp[r][c] = matrix[r][c] + min( 
                        dp[r - 1][c - 1] , 
                        dp[r - 1][c]  , 
                        dp[r - 1][c + 1]
                    )
        return min(dp[row - 1])
