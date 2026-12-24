class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        feq = Counter(nums)
        maxi = -1
        for i in range(len(nums)-1,-1,-1):
            if -(nums[i]) in feq:
                maxi = max(maxi, nums[i])
        return maxi