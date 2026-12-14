class Solution:
    def maxFreqSum(self, s: str) -> int:
        v={}
        c={}
        for i in s:
            if i in ['a','e','i','o','u']:
                if i not in v:
                    v[i]=1
                else:
                    v[i]+=1
            else:
                if i not in c:
                    c[i]=1
                else:
                    c[i]+=1
        a=max(v.values(),default=0)
        b=max(c.values(),default=0)
        return a+b