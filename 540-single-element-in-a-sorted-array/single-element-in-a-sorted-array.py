class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        fre=Counter(nums)
        for i in fre:
            if fre[i]==1:
                return i