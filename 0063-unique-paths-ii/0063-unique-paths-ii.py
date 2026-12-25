class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        """
        :type obstacleGrid: List[List[int]]
        :rtype: int
        """
        if obstacleGrid[0][0] == 1 : 
            return 0 
        m = len(obstacleGrid)
        n = len(obstacleGrid[0]) 
        dp = [ [0] * n for _ in range(m)] 
        isObstacleBefore = False 
        for i in range(m) : 
            if obstacleGrid[i][0] == 1 : 
                isObstacleBefore = True 
            if  isObstacleBefore : 
                dp[i][0] = 0 
            else : 
                dp[i][0] = 1 
        isObstacleBefore = False 
        for i in range(n) : 
            if obstacleGrid[0][i] == 1 : 
                isObstacleBefore = True 
            if  isObstacleBefore : 
                dp[0][i] = 0 
            else : 
                dp[0][i] = 1
        for i in range(1 , m) : 
            for j in range(1 , n) :
                if obstacleGrid[i][j] == 1 : 
                    dp[i][j] = 0 
                else : 
                    dp[i][j] = dp[i - 1][j] + dp[i][j - 1] 
        return dp[m - 1][n - 1]