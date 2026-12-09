# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head and head.next:
            result = self.reverseList(head.next)
            next = head.next
            head.next = None
            next.next = head
            return result
        else:
            return head