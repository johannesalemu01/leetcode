class Solution:
    def minimumPushes(self, word: str) -> int:
        
        temp_sum=0
        n=len(word)

        remainder=n%8

        if n<=8:
            return n

        if remainder ==0:
            qoutient=n//8
            for i in range(1,qoutient+1):
                temp_sum+=8*i
            return temp_sum

        if remainder !=0:
            qoutient=n//8

            for i in range(1,qoutient+1):
                temp_sum+=8*i
            last_one=remainder*(qoutient+1)
            return temp_sum+last_one







       


