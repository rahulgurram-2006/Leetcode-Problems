class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        from collections import Counter
        dic=Counter(words)
        res=[]
        s = dict(sorted(dic.items(), key=lambda item: (-item[1],item[0])))
        for i in range(k):
            fk,fv=list(s.items())[i]
            res.append(fk)
        return res