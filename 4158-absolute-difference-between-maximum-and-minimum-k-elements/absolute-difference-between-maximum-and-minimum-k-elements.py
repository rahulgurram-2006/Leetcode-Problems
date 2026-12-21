class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        if len(nums)<k+1:
            return 0
        else:
            nums.sort()
            maxi=nums[len(nums)-k:]
            mini=nums[:k]
            return sum(maxi)-sum(mini)
