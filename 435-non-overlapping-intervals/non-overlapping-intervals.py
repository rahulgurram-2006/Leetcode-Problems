class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        res = 0
        cp = intervals[0][1]
        for i in range(1, len(intervals)):
            if intervals[i][0] < cp:
                res += 1
            else:
                cp = intervals[i][1]
        return res