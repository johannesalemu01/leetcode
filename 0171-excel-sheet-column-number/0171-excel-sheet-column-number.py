class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        
        n=len(columnTitle)
        total=0

        i=n-1
        for char in columnTitle:
            if i<0:
                break    
            total+=((ord(char)-ord("A"))+1)*pow(26,i)
            i-=1

        return total    

