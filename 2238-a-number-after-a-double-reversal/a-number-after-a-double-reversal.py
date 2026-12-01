class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        s=str(num)
        if s[-1]!='0' or s=='0':
            return True
        return False