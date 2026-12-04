class Solution:
    def countSubstrings(self, s: str) -> int:
        ss=[s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1)]
        def pal(r):
            if r==r[::-1]:
                return True
            return False
        res=0
        for i in ss:
            if pal(i):
                res+=1
        return res