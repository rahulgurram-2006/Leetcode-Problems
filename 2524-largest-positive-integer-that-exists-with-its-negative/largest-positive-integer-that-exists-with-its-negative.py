class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        nums.sort()
        l, r = 0, len(nums) - 1
        while l < r:
            if (-nums[l]) == nums[r]:
                return nums[r]
            if -(nums[l]) < nums[r]:
                r -= 1
            else:
                l += 1
        return -1