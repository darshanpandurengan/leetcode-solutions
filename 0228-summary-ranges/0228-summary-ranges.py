class Solution(object):
    def summaryRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: List[str]
        """
        if not nums : 
            return []
        low = 0 
        high = 0
        res = [] 
        for i in range(1 , len(nums)) : 
            if nums[i] != nums[i - 1] + 1  : 
                if nums[low] == nums[high] : 
                    res.append(str(nums[low])) 
                else :
                    message = str(nums[low]) + "->" + str(nums[high])
                    res.append(message)
                low = i 
                high = i 
            else : 
                high += 1
        if nums[low] == nums[high] : 
            res.append(str(nums[low])) 
        else :
            message = str(nums[low]) + "->" + str(nums[high])
            res.append(message)
        return res
