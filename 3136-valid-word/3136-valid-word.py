class Solution(object):
    def isValid(self, word):
        """
        :type word: str
        :rtype: bool
        """
        isVowelThere = isConsonantThere = 0 
        count = 0 
        for letter in word : 
            if letter.isdigit() : 
                count += 1 
            elif letter.isalpha() : 
                letter = letter.lower()
                count += 1 
                if letter in "aeiou" : 
                    isVowelThere = 1 
                else : 
                    isConsonantThere = 1
            else : 
                return False 
        if (
            isVowelThere and 
            isConsonantThere and 
            count >= 3 
            )  : 
            return True 
        return False 

