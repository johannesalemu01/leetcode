class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        # temp=[]
        # n=len(nums)
        # result=[]


        # for arr in nums:
        #     temp.extend(arr)

        # count=Counter(temp)

        # for num,count in count.items():
        #     if count==n:
        #         result.append(num)

       

        # return sorted(result)        


        result=[]

        for arr in nums:
            result.append(set(arr))

        duplicate=result[0]

        for arr_set in result:
   
            duplicate=duplicate & arr_set

        return sorted(duplicate)    
                

        
