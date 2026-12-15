class Solution:
    def longestPalindrome(self, s: str) -> int:
        dic=Counter(s)
        res=0
        a=1
        for i in dic:
            res+=(dic[i]-(dic[i]%2))
            if dic[i]%2!=0 and a==1:
                res+=1
                a=0
        return res