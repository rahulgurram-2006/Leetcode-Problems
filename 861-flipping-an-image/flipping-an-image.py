class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        res = []
        for i in image :
            li = []
            r = i[::-1]
            for j in r :
                li.append(j ^ 1)
            res.append(li)
        return res