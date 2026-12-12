class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        even=[]
        odd=[]
        for i in range(len(nums)):
            if i%2==0:
                even.append(nums[i])
            else:
                odd.append(nums[i])
        res=[0]*len(nums)
        even.sort()
        m=0
        for i in range(0,len(nums),2):
            res[i]=even[m]
            m+=1
        n=0
        odd.sort(reverse=True)
        for j in range(1,len(nums),2):
            res[j]=odd[n]
            n+=1
        return res