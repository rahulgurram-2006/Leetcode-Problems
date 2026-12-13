class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        alpha_dict = {letter: idx for idx, letter in enumerate(string.ascii_lowercase, start=0)}
        a=''
        for i in firstWord:
            a+=str(alpha_dict[i])
        b=''
        for j in secondWord:
            b+=str(alpha_dict[j])
        c=''
        for k in targetWord:
            c+=str(alpha_dict[k])
        return int(a)+int(b)==int(c)