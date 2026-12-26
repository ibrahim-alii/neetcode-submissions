# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        counter = 0

        while curr:
            curr = curr.next
            counter += 1

        if counter == n:
            return head.next

        curr = head
        counter = counter - n - 1


        while counter > 0:
            curr = curr.next
            counter -= 1
            
        curr.next = curr.next.next    
        return head
    