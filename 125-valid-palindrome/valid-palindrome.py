class Solution:
    def isPalindrome(self, s: str) -> bool:
        li = []
        for i in s:
            if i.isalnum():
                li.append(i.lower())
        l, r = 0, len(li)-1
        while l < r:
            if li[l] != li[r]:
                return False
            l += 1
            r -= 1
        return True