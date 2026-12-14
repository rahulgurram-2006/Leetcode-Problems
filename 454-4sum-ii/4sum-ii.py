class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        res=0
        dic={}
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                a=nums1[i]+nums2[j]
                if a not in dic:
                    dic[a]=1
                else:
                    dic[a]+=1
        for k in range(len(nums3)):
            for l in range(len(nums4)):
                c=nums3[k]+nums4[l]
                if -c in dic:
                    res+=dic[-c]
        return res