class Solution:
    def maxScore(self, nums: list[int], k: int) -> int:
        n = len(nums)
        lsum = 0
        rsum = 0
        msum = 0
        for i in range(0, k) :
            lsum += nums[i]
        msum = lsum
        rind = n - 1
        for j in range(k-1,-1,-1):
            lsum -= nums[j]
            rsum += nums[rind]
            rind -= 1
            msum = max(msum, rsum + lsum)
        return msum