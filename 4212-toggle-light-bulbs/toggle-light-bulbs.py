class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        res = []
        for i in freq:
            if freq[i] % 2 != 0:
                res.append(i)
        res.sort()
        return res