class Solution(object):
    def maxCoins(self, piles):
        """
        :type piles: List[int]
        :rtype: int
        """
        n = len(piles)
        n = 2 * n // 3  
        piles.sort(reverse = True)
        coins = 0
        print(piles)
        for i in range(1 , n  , 2) : 
            coins += piles[i]
        return coins