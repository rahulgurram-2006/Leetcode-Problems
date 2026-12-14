class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        mct=0
        nums=set(nums)
        for i in nums:
            if i-1 not in nums:
                cct=1
                while i+cct in nums:
                    cct+=1
                mct=max(mct,cct)
        return mct