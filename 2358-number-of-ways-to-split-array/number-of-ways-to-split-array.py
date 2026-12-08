class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        res=0
        tsum=sum(nums)
        csum=0
        for i in range(len(nums)-1):
            csum+=nums[i]
            rsum=tsum-csum
            if csum>=rsum:
                res+=1
        return res