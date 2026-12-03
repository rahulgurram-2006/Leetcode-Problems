class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        l1=s1.split(' ')
        l2=s2.split(' ')
        from collections import Counter
        c1=Counter(l1)
        c2=Counter(l2)
        res=[]
        for i in c1:
            if c1[i]==1 and i not in c2:
                res.append(i)
        for j in c2:
            if c2[j]==1 and j not in c1:
                res.append(j)
        return res
