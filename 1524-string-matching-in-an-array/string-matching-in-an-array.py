class Solution:
    def stringMatching(self, words: list[str]) -> list[str]:
        res=[]
        for i in range(len(words)):
            for j in range(len(words)):
                if i!=j:
                    if words[j] in words[i]:
                        res.append(words[j])
        return list(set(res))