class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        res = []
        d, r = len(s), 0
        for i in s:
            if i == 'D':
                res.append(d)
                d -= 1
            else:
                res.append(r)
                r += 1
        res.append(d)
        return res