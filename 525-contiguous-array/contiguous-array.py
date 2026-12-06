class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        # arr=[nums[i:j+1] for i in range(len(nums)) for j in range(i,len(nums))]
        # res=0
        # for i in arr:
        #     z=i.count(0)
        #     o=i.count(1)
        #     if z==o:
        #         res=max(res,z+o)
        # return res
        ps=0
        ml=0
        dic={0:-1}
        for i in range(len(nums)):
            if nums[i]==0:
                ps-=1
            else:
                ps+=1
            if ps in dic:
                r=i-dic[ps]
                ml=max(ml,r)
            else:
                dic[ps]=i
        return ml