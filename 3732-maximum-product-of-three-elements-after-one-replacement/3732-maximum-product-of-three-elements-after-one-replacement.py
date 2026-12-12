class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)               

        return abs(nums[-1])*abs(nums[-2])*100000    

