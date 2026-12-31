class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        res = set()
        li = list(set(nums))
        for i in range(len(li)) :
            f, l = -1, -1
            for j in range(len(nums)) :
                if li[i] == nums[j] :
                    if f == -1 :
                        f = j
                    l = j
                r = True
            for x in range(f, l + 1) :
                if nums[x] != li[i] :
                    r = False
                    break 
            if r :
                res.add(li[i])
        return len(res)