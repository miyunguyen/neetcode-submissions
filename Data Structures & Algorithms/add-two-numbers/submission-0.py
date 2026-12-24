# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0

        cur1 = l1
        cur2 = l2

        dummy = ListNode(-1)
        res = dummy

        while carry != 0 or cur1 or cur2:
            num1 = cur1.val if cur1 else 0
            num2 = cur2.val if cur2 else 0
            total = num1 + num2

            if carry == 1:
                total += 1

            if total > 9:
                carry = 1
            else:
                carry = 0

            res.next = ListNode(total % 10)
            res = res.next
            cur1 = cur1.next if cur1 else None
            cur2 = cur2.next if cur2 else None

        return dummy.next