class Solution:
    def maxDifference(self, s: str) -> int:
        freq=Counter(s)
        maxi=0
        mini=float('inf')
        for i in freq:
            if freq[i]%2!=0:
                maxi=max(maxi,freq[i])
            else:
                mini=min(mini,freq[i])
        return maxi-mini