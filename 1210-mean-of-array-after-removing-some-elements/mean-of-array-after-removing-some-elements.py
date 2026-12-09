class Solution:
    def trimMean(self, arr: list[int]) -> float:
        arr.sort()
        r=int(len(arr)*0.05)
        return sum(arr[r:len(arr)-r])/(len(arr)-2*r)