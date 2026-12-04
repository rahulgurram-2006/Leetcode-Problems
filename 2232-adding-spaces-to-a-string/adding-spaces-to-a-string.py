class Solution:
    def addSpaces(self, s: str, spaces: list[int]) -> str:
        res=''
        pre=0
        for i in spaces:
            res+=s[pre:i]
            res+=' '
            pre=i
        res+=s[pre:]
        return res