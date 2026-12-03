class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        res=0
        from collections import Counter
        c1=Counter(nums)
        for i in c1:
            if c1[i]==1:
                res+=i
        return res