class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        Fr="qwertyuiop"
        Sr="asdfghjkl"
        Tr="zxcvbnm"
        Fr=set(Fr)
        Sr=set(Sr)
        Tr=set(Tr)
        res=[]
        for i in words:
            a=set(i.lower())
            if (a.issubset(Fr)) or (a.issubset(Sr)) or (a.issubset(Tr)):
                res.append(i)
        return res