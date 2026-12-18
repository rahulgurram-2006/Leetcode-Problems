class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        m, n = len(mat), len(mat[0])

        row_max = set()
        col_max = set()

        # Find maximum position in every row
        for i in range(m):
            j = mat[i].index(max(mat[i]))
            row_max.add((i, j))

        # Find maximum position in every column
        for j in range(n):
            max_row = 0
            for i in range(m):
                if mat[i][j] > mat[max_row][j]:
                    max_row = i
            col_max.add((max_row, j))

        # Find intersection
        common = row_max & col_max

        if common:
            return list(common.pop())

        return []