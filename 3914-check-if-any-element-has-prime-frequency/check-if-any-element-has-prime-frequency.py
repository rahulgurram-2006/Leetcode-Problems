class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        def prime(n):
            if n<=1:
                return False
            else:
                for i in range(2,int(n**0.5)+1):
                    if n%i==0:
                        return False
                return True
        from collections import Counter
        dic=Counter(nums)
        for i in dic:
            a=prime(dic[i])
            if a:
                return True
        return False