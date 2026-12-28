class Solution:
    def rotatedDigits(self, n: int) -> int:
        def rotate(val) :
            s = val
            r = 0
            change = False
            while val != 0 :
                rem = val % 10
                if rem == 0 or rem == 1 or rem == 8 :
                    r = (r * 10) + rem
                elif rem == 2 :
                    r = (r * 10) + 5
                    change  = True
                elif rem == 5 :
                    r = (r * 10) + 2
                    change  = True
                elif rem == 6 :
                    r = (r * 10) + 9
                    change  = True
                elif rem == 9 :
                    r = (r * 10) + 6
                    change  = True
                else :
                    return False
                val = val // 10
            return change
        res = 0
        for i in range(1, n + 1) :
            if rotate(i) :
                res += 1
        return res
        