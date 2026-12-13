class Solution:
    def replaceDigits(self, s: str) -> str:
        import string
        alphabet_dict = {letter: index for index, letter in enumerate(string.ascii_lowercase, start=1)}
        res=''
        for i in range(0,len(s)-1,2):
            ele=alphabet_dict[s[i]]
            res+=s[i]
            c=int(s[i+1])
            tc=c+ele
            key = next((k for k, v in alphabet_dict.items() if v == tc), None)
            res+=key
        if s[-1].isalpha():
            res+=s[-1] 
        return res