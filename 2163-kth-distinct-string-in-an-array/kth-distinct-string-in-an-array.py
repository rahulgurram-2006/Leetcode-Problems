class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        li = []
        for i in freq :
            if freq[i] == 1 :
                li.append(i)
        if len(li) < k :
            return ""
        return li[k-1]