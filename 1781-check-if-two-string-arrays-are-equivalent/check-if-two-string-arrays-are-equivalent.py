class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        # res1=''
        # for i in word1:
        #     res1+=i
        # res2=''
        # for j in word2:
        #     res2+=j
        # return res1==res2
        return ''.join(word1)==''.join(word2)