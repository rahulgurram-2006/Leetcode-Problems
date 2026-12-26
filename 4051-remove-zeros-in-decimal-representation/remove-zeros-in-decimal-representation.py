class Solution:
    def removeZeros(self, n: int) -> int:
        # res1 = []
        # while n != 0 :
        #     rem = n % 10
        #     if rem != 0:
        #         res1.append(rem)
        #     n = n // 10
        # res = 0
        # for i in res1[::-1]:
        #     res = (res * 10) + i
        # return res
        return int(str(n).replace('0',''))