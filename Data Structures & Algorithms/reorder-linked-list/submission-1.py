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

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not (list1 and list2):
            return list1 if not list2 else list2
        list1.next = self.mergeTwoLists(list2, list1.next)
        return list1

    def reorderList(self, head: Optional[ListNode]) -> None:
        pointer = head
        length = 1
        while pointer.next:
            length += 1
            pointer = pointer.next
        if length == 1:
            return
        pointer = head
        while length//2:
            if length == 2 or length == 3:
                middle = pointer.next
                pointer.next = None
            pointer = pointer.next
            length -= 2
        middle = self.reverseList(middle)
        self.mergeTwoLists(head, middle)