class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if len(flowerbed)==1:
            if n==0 or (n==1 and flowerbed[0]==0):
                return True
            else:
                return False
        for i in range(len(flowerbed)):
            if n==0:
                return True
            le=(i==0 or flowerbed[i-1]==0)
            re=(i==len(flowerbed)-1 or flowerbed[i+1]==0)
            if flowerbed[i]==0 and le and re:
                flowerbed[i]=1
                n-=1
        return n==0