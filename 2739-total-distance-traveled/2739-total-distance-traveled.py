class Solution(object):
    def distanceTraveled(self, mainTank, additionalTank):
        """
        :type mainTank: int
        :type additionalTank: int
        :rtype: int
        """
        max_distance = 0 

        while mainTank > 0 : 
            if mainTank >= 5 : 
                max_distance += 50 
                mainTank -= 5 
            else : 
                max_distance += mainTank * 10 
                break 
            if additionalTank : 
                additionalTank -= 1 
                mainTank += 1 
        return max_distance 