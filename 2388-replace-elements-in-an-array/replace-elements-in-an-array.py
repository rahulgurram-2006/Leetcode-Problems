class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic={}
        for j in range(len(nums)):
            dic[nums[j]]=j
        for i in range(len(operations)):
            a,b=operations[i][0],operations[i][1]
            nums[dic[a]]=b
            dic[b]=dic[a]
            del dic[a]
        return nums