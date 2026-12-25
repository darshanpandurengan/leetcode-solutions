class Solution(object):
    def minCost(self, n):
        """
        :type n: int
        :rtype: int
        """
        # bottom - up approach 
        dp = [0] * n 
        for i in range(1 , n) : 
            dp[i] = dp[i - 1] + i 
        return dp[n - 1]