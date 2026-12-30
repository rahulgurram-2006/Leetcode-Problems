class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        for i in freq :
            if freq[i] == 1 :
                k -= 1
                if k == 0 :
                    return i
        return ""
