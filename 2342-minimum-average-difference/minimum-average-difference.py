class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        mini = float('inf')
        ind=0
        sumi=0
        tsum=sum(nums)
        for i in range(len(nums)):
            sumi+=nums[i]
            if i!=len(nums)-1:
                su=(tsum-sumi)//(len(nums)-i-1)
            else:
                su=0
            a=abs((sumi//(i+1))-su)
            if a<mini:
                mini=a
                ind=i
        return ind