class Solution(object):
    def maxUncrossedLines(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: int
        """
        m , n = len(nums1) + 1 , len(nums2) + 1 
        dp = [ [0] * n for _ in range(m)] 
        for r in range(m - 1) : 
            for c in range(n - 1) : 
                if nums1[r] == nums2[c] : 
                    dp[r + 1][c + 1] = dp[r][c] + 1 
                else : 
                    dp[r + 1][c + 1] = max(
                        dp[r][c + 1] , 
                        dp[r + 1][c]
                    ) 
        return dp[m - 1][n - 1]