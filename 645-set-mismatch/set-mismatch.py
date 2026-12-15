class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        dic=Counter(nums)
        li=[0]*2
        for i in range(1,len(nums)+1):
            if i not in dic:
                li[1]=i
            if dic[i]==2:
                li[0]=i
        return li