class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        res = 0 
        for sentence in sentences : 
            no_of_words = len(sentence.split(" ") ) 
            if no_of_words > res : 
                res = no_of_words 
        return res 