class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        res=[]
        l,r=0,len(nums)-1
        nums.sort()
        while l<r:
            res.append((nums[l]+nums[r])/2)
            l+=1
            r-=1
        return len(list(set(res)))