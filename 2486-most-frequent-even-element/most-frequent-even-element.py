class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        dic={}
        for i in nums:
            if i%2==0:
                dic[i]=dic.get(i,0)+1
        if not dic:
            return -1
        mf=max(dic.values())
        dic=dict(sorted(dic.items()))
        for i in dic:
            if dic[i]==mf:
                return i