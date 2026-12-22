class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d = {} 
        for word in strs : 
            freq = [0] * 26 
            for ch in word : 
                freq[ord(ch) - ord("a")] += 1 
            key = ",".join(map(str , freq)) 
            if key not in d : 
                d[key] = [] 
            d[key].append(word) 
        res = [] 
        for v in d.values()  : 
            res.append(v) 
        return res 