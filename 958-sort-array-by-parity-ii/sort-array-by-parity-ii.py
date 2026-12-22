class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        even=[]
        odd=[]
        for i in nums:
            if i%2==0:
                even.append(i)
            else:
                odd.append(i)
        res=[0]*len(nums)
        for i in range(len(res)):
            if i%2==0:
                res[i]=even[-1]
                even.pop()
            else:
                res[i]=odd[-1]
                odd.pop()
        return res