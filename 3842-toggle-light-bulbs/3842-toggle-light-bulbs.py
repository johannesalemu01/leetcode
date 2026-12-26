class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        count=Counter(bulbs)
        result=[]

        for num,count in count.items():
            if count%2!=0:
                result.append(num)

        return sorted(result)       