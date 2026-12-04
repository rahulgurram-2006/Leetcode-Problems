class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p,n=[],[]
        for i in nums:
            if i>0:
                p.append(i)
            else:
                n.append(i)
        res=[]
        for i in range(len(nums)):
            if i%2==0:
                res.append(p[0])
                p.remove(p[0])
            else:
                res.append(n[0])
                n.remove(n[0])
        return res