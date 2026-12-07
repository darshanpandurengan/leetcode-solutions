class Solution(object):
    def checkArithmeticSubarrays(self, nums, l, r):
        """
        :type nums: List[int]
        :type l: List[int]
        :type r: List[int]
        :rtype: List[bool]
        """
        res = [] 
        j = 0 
        m = len(l) - 1 
        while j <= m : 
            arr = nums[l[j] : r[j] + 1] 
            arr.sort() 
            if len(arr) >= 2 : 
                flag = True 
                for i in range(1 , len(arr) - 1) : 
                    if arr[i] - arr[i - 1] != arr[i + 1] - arr[i] : 
                        flag = False 
                        break
                res.append(flag)
            else : 
                res.append(False) 
            j += 1 
        return res  