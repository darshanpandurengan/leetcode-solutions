class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq = {}
        num_index = {} 
        for idx , num in enumerate(nums) : 
            if num in freq : 
                freq[num] += 1
            else : 
                freq[num] = 1 
            if num not in num_index :
                num_index[num] = [] 
            num_index[num].append(idx)
        mx = max(freq.values()) 
        min_length = float("inf") 
        for key , value in freq.items() : 
            if value == mx : 
                curr_length = num_index[key][-1] - num_index[key][0] + 1 
                if curr_length < min_length : 
                    min_length = curr_length 
        return min_length 