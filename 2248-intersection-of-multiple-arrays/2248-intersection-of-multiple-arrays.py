class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        temp=[]
        n=len(nums)
        result=[]


        for arr in nums:
            temp.extend(arr)

        count=Counter(temp)

        for num,count in count.items():
            if count==n:
                result.append(num)

        print(result)        

        return sorted(result)        
