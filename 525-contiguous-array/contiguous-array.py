class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        pf=0
        dic={0:-1}
        ml=0
        for i in range(len(nums)):
            if nums[i]==0:
                pf-=1
            else:
                pf+=1
            if pf in dic:
                ml=max(ml,i-dic[pf])
            else:
                dic[pf]=i
        return ml