# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l1val = ""
        l2val = ""
        while l1:
            l1val += str(l1.val)
            l1 = l1.next
        while l2:
            l2val += str(l2.val)
            l2 = l2.next
        
        total = str(int(l1val[::-1]) + int(l2val[::-1]))[::-1]

        dummy = ListNode()
        curr = dummy
        for digit in total:
            curr.next = ListNode(int(digit))
            curr = curr.next
        return dummy.next
        
