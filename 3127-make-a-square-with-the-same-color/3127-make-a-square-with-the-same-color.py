class Solution(object):
    def canMakeSquare(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: bool
        """
        combinations = [
            [ [0 , 0] , [0 , 1] , [1 , 0] , [1 , 1] ] ,
            [ [0 , 1] , [0 , 2] , [1 , 1] , [1 , 2] ] , 
            [ [1 , 0] , [1 , 1] , [2 , 0] , [2 , 1] ] , 
            [ [1 , 1] , [1 , 2] , [2 , 1] , [2 , 2] ]
        ]

        for row in combinations : 
            c = 0 
            for x , y in row : 
                if grid[x][y] == "B" : 
                    c += 1 
                else : 
                    c -= 1
            if abs(c) > 0 : 
                return True 
        return False 