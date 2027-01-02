class Solution:
    def secondHighest(self, s: str) -> int:
        Fm = -1
        Sm = -1
        for i in s :
            if i.isdigit() :
                if int(i) > Fm :
                    Sm = Fm
                    Fm = int(i)
                elif int(i) < Fm and int(i) > Sm :
                    Sm = int(i)
        return Sm