class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        res=[]
        dic={}
        for i in nums:
            for j in i:
                if j not in dic:
                    dic[j]=1
                else:
                    dic[j]+=1
                if dic[j]%len(nums)==0:
                    res.append(j)
        return sorted(res)