class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:

        result=[]

        set1=set(nums1)
        set2=set(nums2)

        set1_only=set1-set2
        set2_only=set2-set1


        return [list(set1_only),list(set2_only)]
        