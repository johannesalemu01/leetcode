class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:

        num1_count=Counter(nums1)
        num2_count=Counter(nums2)

        result=[]

        for num,count in num1_count.items():
            if num in num2_count:
                min_intersection=min(num1_count[num],num2_count[num])
                result.extend([num]*min_intersection)

        return result        
        