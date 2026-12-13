class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        res=0
        allowed=set(allowed)
        for i in words:
            ele=set(i)
            if ele.issubset(allowed):
                res+=1
        return res