class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        dic={}
        li=[]
        li=sorted(set(arr))
        for i in range(len(li)):
            dic[li[i]]=i+1
        li=[]
        for i in arr:
            li.append(dic[i])
        return li