class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check(s, l, r):
            a, b = l, r
            while a < b:
                if s[a] != s[b]:
                    return False
                a += 1
                b -= 1
            return True
        count = 0
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return check(s, l + 1, r) or check(s, l, r - 1)
            l += 1
            r -= 1
        return True