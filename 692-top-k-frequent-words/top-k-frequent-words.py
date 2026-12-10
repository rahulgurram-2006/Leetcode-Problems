class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        counts=Counter(words)
        ordered = sorted(counts, key=lambda word:(-counts[word], word))
        return ordered[:k]