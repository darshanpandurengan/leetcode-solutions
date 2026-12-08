class Solution(object):
    def valueAfterKSeconds(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        MOD = 10 ** 9 + 7 
        arr = [1] * n 
        for _ in range(k) : 
            for i in range(1 , n) : 
                arr[i] = arr[i] + arr[i - 1]
        return arr[n - 1] % MOD