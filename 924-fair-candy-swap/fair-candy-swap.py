class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        sumA = sum(aliceSizes)
        sumB = sum(bobSizes)
        res = []
        freq = Counter(aliceSizes)
        for i in range(len(bobSizes)) :
            a = (bobSizes[i] + ((sumA - sumB) // 2))
            if a in freq :
                return [a, bobSizes[i]]