class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        from collections import Counter
        c=Counter(nums)
        for i in c:
            if c[i]==1:
                return i
        