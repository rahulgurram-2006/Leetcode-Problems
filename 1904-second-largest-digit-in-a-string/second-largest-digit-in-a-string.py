class Solution:
    def secondHighest(self, s: str) -> int:
        Fm = []
        for i in s :
            if i.isdigit() :
                Fm.append(int(i))
        Fm = list(set(Fm))
        Fm.sort()
        if len(Fm) >= 2 :
            return Fm[-2]
        return -1