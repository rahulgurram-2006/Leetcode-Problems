class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        # Algorithm: Two-pass approach
        # Pass 1: Left to Right
        # 1. Initialize prev = -infinity.
        # 2. Traverse the string from left to right.
        # 3. Whenever s[i] == c, update prev = i.
        # 4. Calculate res[i] = i - prev.
        # Pass 2: Right to Left
        # 1. Initialize next = infinity.
        # 2. Traverse the string from right to left.
        # 3. Whenever s[i] == c, update next = i.
        # 4. Update res[i] = min(res[i], next - i).
        res = [0] * len(s)
        l, r = 0, 0
        prev = float('-inf')
        for i in range(len(s)) :
            if s[i] == c :
                prev = i
            res[i] = i - prev
        next = float('inf')
        for i in range(len(s)-1,-1,-1):
            if s[i] == c :
                next = i
            res[i] = min(res[i], next - i)
        return res