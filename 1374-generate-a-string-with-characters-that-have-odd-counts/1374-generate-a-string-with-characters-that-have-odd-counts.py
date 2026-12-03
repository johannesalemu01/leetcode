class Solution:
    def generateTheString(self, n: int) -> str:


        if n%2!=0:
            value=["a"]*(n)
            return "".join(value)
        else:
            value=["a"]*(n-1)+['b']   
        return "".join(value)



        