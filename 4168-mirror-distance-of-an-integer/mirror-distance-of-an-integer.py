class Solution:
    def mirrorDistance(self, n: int) -> int:
        res = str(n)[::-1]
        return abs(n - int(res))