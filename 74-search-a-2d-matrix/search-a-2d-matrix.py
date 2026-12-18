class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        l=0
        r=(m*n)-1
        while l<=r:
            mid=(l+r)//2
            a=matrix[mid//n][mid%n]
            if a==target:
                return True
            if a<target:
                l=mid+1
            else:
                r=mid-1
        return False