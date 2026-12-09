class Solution:
    def specialArray(self, nums: list[int]) -> int:
        for i in range(len(nums)+1):
            ct=0
            for j in range(len(nums)):
                if nums[j]>=i:
                    ct+=1
            if ct==i:
                return i
        return -1