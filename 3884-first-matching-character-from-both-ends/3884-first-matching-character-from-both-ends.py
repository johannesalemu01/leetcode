class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left=0
        right=len(s)-1

        while right>=left:
            if s[left]==s[right]:
                return left
            left+=1
            right-=1    

        return -1    
        