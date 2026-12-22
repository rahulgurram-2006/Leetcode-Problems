class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # fre=Counter(s)
        # counts=[]
        # for i in fre:
        #     counts.append(fre[i])
        # counts.sort()
        # d=len(counts)-k
        # if d<=0:
        #     return 0
        # else:
        #     return sum(counts[:d])
        dic=Counter(s)
        ct=sorted(dic.values(),reverse=True)
        return sum(ct[k:])