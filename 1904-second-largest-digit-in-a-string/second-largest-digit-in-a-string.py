class Solution:
    def secondHighest(self, s: str) -> int:
        li=[]
        for i in s:
            if i.isdigit():
                if i not in li:
                    li.append(i)
        li.sort(reverse=True)
        if len(li)>=2:
            return int(li[1])
        return -1
        