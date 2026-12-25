class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        freq = Counter(arr)
        freq = dict(sorted(freq.items(), key = lambda x : x[1], reverse = True))
        total = 0
        count = 0
        for i in freq:
            total += freq[i]
            count += 1
            if total >= (len(arr) // 2):
                return count