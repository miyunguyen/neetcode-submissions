# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # fast and slow pointer
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow is now at the middle: head to slow - first haf, slow.next to fast - second half
        # TODO: reverse the second half
        second = slow.next
        slow.next = None # break the link between two halves

        prev = None
        curr = second
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        
        # prev is now head of reversed second half

        # merge two halves
        first, second = head, prev

        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
        

        
