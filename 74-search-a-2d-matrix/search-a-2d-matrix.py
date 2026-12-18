class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        l=0
        r=(m*n)-1
        while l<=r:
            mid=(l+r)//2
            if matrix[(l+r)//2//len(matrix[0])][(l+r)//2%len(matrix[0])]==target:
                return True
            if matrix[(l+r)//2//len(matrix[0])][(l+r)//2%len(matrix[0])]<target:
                l=(l+r)//2+1
            else:
                r=(l+r)//2-1
        return False