class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        freq1 = {}
        res = []
        for i in nums1:
            if i not in freq1 :
                freq1[i] = 1
        freq2 = {}
        for j in nums2:
            if j not in freq2:
                freq2[j] = 1
            if j in freq1 :
                res.append(j)
        freq3 = {}
        for k in nums3:
            if k not in freq3 :
                freq3[k] = 1
            if k in freq1 or k in freq2:
                res.append(k)
        return list(set(res))