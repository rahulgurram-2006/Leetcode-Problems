class Solution:
    def sortColors(self, arr: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #bubble sort
        # n=len(nums)
        # for i in range(n-1):
        #     swapped=False
        #     for j in range(n-i-1):
        #         if nums[j]>nums[j+1]:
        #             nums[j], nums[j+1] = nums[j+1], nums[j]
        #             swapped = True
        #     if not swapped:
        #         break




        n = len(arr)
        def partition(l, h):
            pivot = arr[l]
            st = l
            en = h
            while st < en:
                while st <= h and arr[st] <= pivot:
                    st += 1
                while arr[en] > pivot:
                    en -= 1
                if st < en:
                    arr[st], arr[en] = arr[en], arr[st]
            arr[l], arr[en] = arr[en], arr[l]
            return en

        def quickSort(l, h):
            if l < h:
                pivot = partition(l, h)
                quickSort(l, pivot-1)
                quickSort(pivot+1, h)

        quickSort(0, n-1)
        return arr