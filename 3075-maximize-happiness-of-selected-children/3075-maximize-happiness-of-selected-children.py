class Solution(object):
    def maximumHappinessSum(self, happiness, k):
        """
        :type happiness: List[int]
        :type k: int
        :rtype: int
        """
        happiness.sort() 
        reductionFactor = 0 
        n = len(happiness)
        res = 0 
        for i in range(n - 1 , -1 , -1) : 
            res += max(0 , happiness[i] - reductionFactor)
            reductionFactor += 1 
            k -= 1 
            if k == 0 : 
                break 
        return res 
        