class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        mmax=0
        cmax=1
        for i in range(len(nums)-1):
            if nums[i]<nums[i+1]:
                cmax+=1
                mmax=max(cmax,mmax)
            else:
                cmax=1
                mmax=max(cmax,mmax)
        mmax=max(cmax,mmax)
        return mmax