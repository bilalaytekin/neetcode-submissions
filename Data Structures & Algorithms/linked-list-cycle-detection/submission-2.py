# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        left = head
        if head and head.next:
            right = head.next
        else:
            return False
        while left and right and left.val != right.val:
            left = left.next
            right = right.next
            if right and right.next:
                right = right.next
            else:
                return False
        return not not(left and right)