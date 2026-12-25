class Solution:
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        nums = sorted(nums, key = lambda x : int(x), reverse = True)
        return nums[k-1]