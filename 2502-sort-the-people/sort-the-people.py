class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        freq = {}
        for i in range(len(names)):
            freq[heights[i]] = names[i]
        sort = sorted(freq,reverse=True)
        res = []
        for i in sort:
            res.append(freq[i])
        return res