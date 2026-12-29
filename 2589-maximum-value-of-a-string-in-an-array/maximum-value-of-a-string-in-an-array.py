class Solution:
    def maximumValue(self, strs: list[str]) -> int:
        res = 0
        for i in strs :
            if i.isdecimal() :
                res = max(res, int(i))
            else :
                res = max(res, len(i))
        return res