class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        from collections import Counter
        c1=Counter(words1)
        c2=Counter(words2)
        r=0
        for i in c1:
            if c1[i]==1 and i in c2 and c2[i]==1:
                r+=1
        return r