# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        demo=ListNode(0,head)

        prev=demo

        while prev.next:
            if prev.next.val==val:
                prev.next=prev.next.next
          
            else:

                prev=prev.next    

        return demo.next    