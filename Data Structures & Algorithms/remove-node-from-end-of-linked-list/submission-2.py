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

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        head = self.reverseList(head)
        newHead = ListNode()
        newHead.next = head
        pointer = newHead
        while n-1:
            n -= 1
            pointer = pointer.next
        if pointer.next:
            pointer.next = pointer.next.next
        return self.reverseList(newHead.next)
