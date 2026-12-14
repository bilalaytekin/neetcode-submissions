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

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        pointer = l1
        while l2:
            digit = (pointer.val+l2.val)%10
            carry = (pointer.val+l2.val)//10
            if pointer.next:
                pointer.next.val += carry
            else:
                pointer.next = ListNode(carry)
            pointer.val = digit
            pointer = pointer.next
            l2 = l2.next
        pointer = l1
        carry = 0
        result = 0
        while pointer:
            if pointer.val >= 10:
                if pointer.next:
                    pointer.next.val += 1
                else:
                    pointer.next = ListNode(1)
            pointer.val = pointer.val%10
            result = result*10+pointer.val
            pointer = pointer.next
        if result == 0:
            return ListNode(0)
        l1 = self.reverseList(l1)
        while l1 and l1.val == 0:
            l1 = l1.next
        return self.reverseList(l1)