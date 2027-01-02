class Solution(object):
    def sortPeople(self, names, heights):
        """
        :type names: List[str]
        :type heights: List[int]
        :rtype: List[str]
        """
        res = list(zip(heights,names))
        res.sort(reverse = True) 
        return [name for height , name in res]