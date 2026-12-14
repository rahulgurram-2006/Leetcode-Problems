class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        res=set()
        seen=set()
        for i in range(len(s)-9):
            st=s[i:i+10]
            if st in seen:
                res.add(st)
            else:
                seen.add(st)
        return list(set(res))