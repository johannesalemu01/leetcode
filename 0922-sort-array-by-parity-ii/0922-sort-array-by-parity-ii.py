class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        left=0
        right=1
        even=[]
        odd=[]
        result=[]

        for num in nums:
            if num%2==0:
                even.append(num)
            else:

              odd.append(num)

        combined=zip(even,odd)

        for even,odd in combined:
            result.extend([even,odd])  

        return result          


        