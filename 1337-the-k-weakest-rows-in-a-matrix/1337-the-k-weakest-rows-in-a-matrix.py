class Solution(object):
    def kWeakestRows(self, mat, k):
        """
        :type mat: List[List[int]]
        :type k: int
        :rtype: List[int]
        """
        res = [] 
        c = 0 
        for row in mat : 
            res.append([sum(row) , c]) 
            c += 1 
        res.sort(key = lambda x : ( x[0] ,x[1] ) , reverse = True)
        n = len(res) 
        ans = [] 
        for i in range(n - 1 , -1 , -1) : 
            ans.append(res[i][1]) 
            k -= 1 
            if k == 0 : 
                break 
        return ans 