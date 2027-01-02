class Solution:
    def secondHighest(self, s: str) -> int:
        Fm = -1
        Sm = -1
        for i in s :
            if i.isdigit() :
                a = int(i)
                if a > Fm :
                    Sm = Fm
                    Fm = a
                elif a < Fm and a > Sm :
                    Sm = a
        return Sm