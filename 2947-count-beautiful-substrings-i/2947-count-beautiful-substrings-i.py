class Solution(object):
    def beautifulSubstrings(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        res = 0 
        VOWELS = set("aeiou") 
        n = len(s) 
        for i in range(n) :
            vowels_count = 0 
            consonants_count = 0 
            for j in range(i ,  n ) : 
                if s[j] in VOWELS :
                    consonants_count += 1 
                else : 
                    vowels_count += 1 
                if ( 
                        vowels_count == consonants_count 
                        and 
                        (vowels_count * consonants_count) % k == 0 
                    ) : 
                    res += 1 
        return res 