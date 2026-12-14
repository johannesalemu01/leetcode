class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        
        position_arr2={}
        count_arr1=Counter(arr1)


        result=[]

        for i,num in enumerate(arr2):
            position_arr2[num]=i

        arr1.sort(key=lambda x: (position_arr2.get(x,float('inf')),x))

        
        return arr1


        
            





