class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        
        left=0
        right=1
        result=[]

        while right < len(nums):

            result.extend([nums[right]]*nums[left])
            right+=2
            left+=2

        
        return result       



