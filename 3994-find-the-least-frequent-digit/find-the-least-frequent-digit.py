class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        from collections import Counter
        n=str(n)
        dic=Counter(n)
        a=min(dic.values())
        li=[]
        for i in dic:
            if dic[i]==a:
                li.append(i)
        return int(min(li))