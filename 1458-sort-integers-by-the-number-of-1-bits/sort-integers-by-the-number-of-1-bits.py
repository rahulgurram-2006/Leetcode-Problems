class Solution:
    def sortByBits(self, arr: list[int]) -> list[int]:
        # freq={}
        # for i in arr:
        #     b=bin(i)[2:]
        #     a=b.count('1')
        #     freq[i]=a
        # freq=dict(sorted(freq.items(),key=lambda item: (item[1],item[0])))
        # res=[]
        # for i in freq:
        #     res.append(i)
        # return res
        return sorted(arr, key=lambda x: (bin(x).count('1'), x))