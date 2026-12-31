class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        cur_alt,max_alt=0,0

        for point in gain:
            cur_alt +=point
            max_alt=max(max_alt,cur_alt)

        return max_alt    
