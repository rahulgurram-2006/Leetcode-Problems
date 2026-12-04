class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        l=0
        r=int(c**0.5)
        sumi=0
        while l<=r:
            sumi=l**2+r**2
            if sumi==c:
                return True
            elif sumi>c:
                r-=1
            else:
                l+=1
        return False 