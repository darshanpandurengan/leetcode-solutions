class Solution(object):
    def reverseSubmatrix(self, grid, x, y, k):
        """
        :type grid: List[List[int]]
        :type x: int
        :type y: int
        :type k: int
        :rtype: List[List[int]]
        """
        for i in range(k) : 
            top = x
            bottom = x + k - 1 
            while top < bottom : 
                grid[top][y + i] , grid[bottom][y + i] = ( 
                    grid[bottom][y + i] , grid[top][y + i] 
                )
                top += 1 
                bottom -= 1 
        return grid 