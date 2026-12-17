class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # fre=Counter(nums)
        # for i in fre:
        #     if fre[i]==1:
        #         return i
        l,r=0,len(nums)-2
        while l<=r:
            m=(l+r)//2
            if m%2==0 and nums[m]==nums[m+1]:
                l=m+2
            elif m%2==0 and nums[m]!=nums[m+1]:
                r=m-1
            elif m%2!=0 and nums[m]==nums[m-1]:
                l=m+1
            else:
                r=m-1
        return nums[l]