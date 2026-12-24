# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
            list_val=[]
            cur=head
            total=0
            while cur:
                list_val.append(cur.val)
                cur=cur.next
            reverse_list=reversed(list(list_val))
            for i,num in enumerate(reverse_list):

                total+=num*pow(2,i)
          

            return total   

                

        