class Solution(object):
    def maxHeightOfTriangle(self, red, blue):
        """
        :type red: int
        :type blue: int
        :rtype: int
        """
        redt = red
        bluet = blue 
        res = 0 
        prev = "R" 
        c = 1
        row = 0 
        while True : 
            if prev == "R" : 
                if red - c >= 0 : 
                    row += 1 
                    red -= c 
                else : 
                    break
                prev = "B"
            else : 
                if blue - c >= 0 : 
                    row += 1 
                    blue -= c
                    prev = "R"
                else : 
                    break 
            c += 1
        c = 1
        prev = "B"
        while True : 
            if prev == "R" : 
                if redt - c >= 0 : 
                    res += 1 
                    redt -= c 
                else : 
                    break
                prev = "B"
            else : 
                if bluet - c >= 0 : 
                    res += 1 
                    bluet -= c
                    prev = "R"
                else : 
                    break 
            c += 1
        return max(res , row)