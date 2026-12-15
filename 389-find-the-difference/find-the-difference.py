class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        dic1=Counter(s)
        dic2=Counter(t)
        for i in t:
            if dic1[i]<dic2[i]:
                return i