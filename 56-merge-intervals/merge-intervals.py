class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = [intervals[0]]
        for i in range(1, len(intervals)):
            cur = intervals[i]
            l = res[-1]
            if cur[0] <= l[1]:
                l[1] = max(l[1], cur[1])
            else:
                res.append(cur)
        return res