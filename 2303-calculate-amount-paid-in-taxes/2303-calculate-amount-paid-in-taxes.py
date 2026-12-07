class Solution(object):
    def calculateTax(self, brackets, income):
        """
        :type brackets: List[List[int]]
        :type income: int
        :rtype: float
        """
        tax = 0 
        prev = 0
        temp = income 
        for u , p in brackets : 
            tax += (min(income , u ) - prev )  * p
            prev = u
            if u >= income : 
                break
        return tax / float(100)
