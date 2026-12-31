class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for i in range(len(edges) - 1) :
            a = edges[i]
            b = edges[i + 1]
            if a[1] == b[0] or a[1] == b[1]:
                return a[1]
