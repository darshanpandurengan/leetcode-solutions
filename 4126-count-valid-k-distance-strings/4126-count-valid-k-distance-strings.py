class Solution(object):
    def countValidStrings(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        return ( 26 ** k)  * ( (25) **  (n - k) ) % (10**9 + 7)