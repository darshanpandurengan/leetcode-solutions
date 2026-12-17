class Solution(object):
    def trimMean(self, arr):
        """
        :type arr: List[int]
        :rtype: float
        """
        arr.sort() 
        n = len(arr) 
        m = n // 20 # 5 % of the element 
        total = sum(arr) 
        for i in range(m) : 
            total -= arr[i] 
        for i in range(n - 1 , n - m - 1 , -1) : 
            total -= arr[i] 
        return (total * 10) / (9.0 * n)