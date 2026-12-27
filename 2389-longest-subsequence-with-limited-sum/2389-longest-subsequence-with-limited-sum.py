class Solution(object):
    def answerQueries(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[int]
        :rtype: List[int]
        """
        res = [] 
        nums.sort() 
        for query in queries : 
            curr_sum = 0
            max_length = 0
            for num in nums : 
                if curr_sum + num > query : 
                    break 
                curr_sum += num 
                max_length += 1 
            res.append(max_length) 
        return res