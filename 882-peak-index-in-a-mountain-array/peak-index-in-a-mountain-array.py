class Solution:
    def peakIndexInMountainArray(self, nums: list[int]) -> int:
        # if len(nums)==1:
        #     return 0
        # for i in range(1,len(nums)-1):
        #     if nums[i-1]<nums[i] and nums[i]>nums[i+1]:
        #         return i
        # if nums[-1]>nums[-2]:
        #     return len(nums)-1
        # if nums[0]>nums[1]:
        #     return 0
        l,r=0,len(nums)-1
        while l<r:
            m=(l+r)//2
            if nums[m]<nums[m+1]:
                l=m+1
            elif nums[m]>nums[m+1]:
                r=m
        return l
             
             
             
             
             
             
             
             
             
             
             
             
             
             