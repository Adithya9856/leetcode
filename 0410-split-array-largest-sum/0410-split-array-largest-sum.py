class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low,high=max(nums),sum(nums)
        ans=high
        while low<=high:
            mid=low+(high-low)//2
            if self.cansplit(nums,k,mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans
    def cansplit(self,nums,k,largesum):
        count=1
        subsum=0
        for num in nums:
            if subsum+num<=largesum:
                subsum+=num
            else:
                count+=1
                subsum=num
        return count<=k
