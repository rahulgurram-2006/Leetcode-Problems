class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1])
        a = 1
        ap=points[0][1]
        for i in range(1, len(points)):
            if points[i][0] > ap:
                a += 1
                ap = points[i][1]
            else:
                ap = min(ap, points[i][1])
        return a