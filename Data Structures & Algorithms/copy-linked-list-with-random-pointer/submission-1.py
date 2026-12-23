"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        orgToCopy = {None: None}

        cur = head
        while cur:
            orgToCopy[cur] = Node(cur.val)
            cur = cur.next

        cur = head

        while cur:
            orgToCopy[cur].next = orgToCopy[cur.next]
            orgToCopy[cur].random = orgToCopy[cur.random]
            cur = cur.next

        return orgToCopy[head]

