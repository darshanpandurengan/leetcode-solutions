class Solution(object):
    def countDominantElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        dominant = 0 
        n = len(nums)
        if n < 2 : 
            return 1
        for i in range(n) :
            if i == 0 : 
                if nums[0] >= nums[1] : 
                    dominant += 1 
            elif i == n - 1 : 
                if nums[n - 1] >= nums[n - 2] : 
                    dominant += 1 
            else : 
                average = (nums[ i - 1] + nums[ i +  1]) / float(2) 
                if float(nums[i]) >= average : 
                    dominant += 1 
        return dominant 