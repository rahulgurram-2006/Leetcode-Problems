class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        m, n = len(mat), len(mat[0])
        l, r = 0, n - 1

        while l <= r:
            mid = (l + r) // 2

            max_row = 0
            for i in range(m):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            left = mat[max_row][mid - 1] if mid > 0 else -1
            right = mat[max_row][mid + 1] if mid < n - 1 else -1

            if mat[max_row][mid] > left and mat[max_row][mid] > right:
                return [max_row, mid]

            elif left > mat[max_row][mid]:
                r = mid - 1

            else:
                l = mid + 1