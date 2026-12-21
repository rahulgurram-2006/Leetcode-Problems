class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        s = [0] * n
        def mergeSort(l, h):
            if l < h:
                m = (l + h) // 2
                mergeSort(l, m)
                mergeSort(m+1, h)
                merge(l, m, h)
        def merge(l, m, h):
            l1 = l
            l2 = m + 1
            i = l
            while l1 <= m and l2 <= h:
                if nums[l1] < nums[l2]:
                    s[i] = nums[l1]
                    l1 += 1
                else:
                    s[i] = nums[l2]
                    l2 += 1
                i += 1
            while l1 <= m:
                s[i] = nums[l1]
                l1 += 1
                i += 1
            while l2 <= h:
                s[i] = nums[l2]
                l2 += 1
                i += 1
            for k in range(l, h+1):
                nums[k] = s[k]
        mergeSort(0, n-1)
        return nums