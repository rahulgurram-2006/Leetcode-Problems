class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        # n_common=set(arr1)^set(arr2)
        # res=[]
        # for i in range(len(arr2)):
        #     a=arr2[i]
        #     ct=arr1.count(a)
        #     r=[a for i in range(ct)]
        #     res.extend(r)
        # n_common=list(n_common)
        # n_common.sort()
        # res.extend(n_common)
        # return res
        from collections import Counter
        dic=Counter(arr1)
        res=[]
        for i in arr2:
            a=dic[i]
            res.extend([i]*a)
            del dic[i]
        dic=dict(sorted(dic.items()))
        for i in dic:
            r=dic[i]
            res.extend([i]*r)
        return res