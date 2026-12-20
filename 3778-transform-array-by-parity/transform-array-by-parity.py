class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        num=[]
        for i in range(len(nums)):
            if nums[i]%2==0:
                num.append(0)
            else:
                num.append(1)
        num.sort()
        return num