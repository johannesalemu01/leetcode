class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:

        n=len(candyType)
        types=set(candyType)
        

        if len(types) <= n//2:
            return len(types)

        else:
            return n//2



        