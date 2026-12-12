class Solution:
    def sortSentence(self, s: str) -> str:
        res=""
        ss=s.split()
        for i in range(len(ss)):
            for j in range(len(ss)):
                if str(i+1) in ss[j]:
                    a=ss[j]
                    res+=a[:-1]
                    if i!=len(ss)-1:
                        res+=' '
        return res
