class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = [] 
        for ch in s :  

            stack.append(ch) # pushing the element 

            while len(stack) >= 2  : 
                char1 = stack[-1]
                char2 = stack[-2]
                a = ( ord(char1) -  ord('a') )  % 26 
                b = ( ord(char2) -  ord('a'))  % 26 
                if abs(a - b) == 1 or abs(a - b) == 25 :
                    stack.pop() 
                    stack.pop() 
                else : 
                    break 
            
        return "".join(stack)
