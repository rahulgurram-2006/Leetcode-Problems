class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        costs.sort(key=lambda x: x[0] - x[1])
        res = 0
        count = 0
        for i in costs:
            if count >= (len(costs) // 2):
                res += i[1]
                count += 1
            else:
                res += i[0]
                count += 1
        return res