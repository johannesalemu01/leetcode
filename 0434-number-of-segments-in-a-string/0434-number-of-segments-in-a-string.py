class Solution:
    def countSegments(self, s: str) -> int:
         if s.strip()=="":
            return 0
         else:   
          s_list=s.strip().split( )


          return len(s_list)