class Solution:
    def checkValid(self, matrix: list[list[int]]) -> bool:
        n = len(matrix)
        res = [i for i in range(1, n + 1)]
        for i in range(n) :
            row = sorted(matrix[i])
            if row != res :
                return False
            col = []
            for j in range(n) :
                col.append(matrix[j][i])
            col.sort()
            if col != res :
                return False
        return True