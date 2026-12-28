class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        
        arr_sort=sorted(arr)
        result=[]
        minimum=float('inf')
        for i in range(1,len(arr_sort)):
            diff=arr_sort[i]-arr_sort[i-1]
            if diff < minimum:
                minimum=diff
                result=[[arr_sort[i-1],arr_sort[i]]]
            elif diff == minimum:
                result.append([arr_sort[i-1],arr_sort[i]])    
          

        return result    