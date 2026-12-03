class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n=len(matrix)
        low=matrix[0][0]
        high=matrix[n-1][n-1]
        while low<high:
            mid=low+(high-low)//2
            if self.count_lessthan_equal(matrix,k,mid):
                high=mid
            else:
                low=mid+1
        return low
    def count_lessthan_equal(self,matrix,k,target):
        n=len(matrix)
        count=0
        row=n-1
        col=0
        while row>=0 and col<n:
            if matrix[row][col]<=target:
                count+=row+1
                col+=1
            else:
                row-=1
        return count>=k