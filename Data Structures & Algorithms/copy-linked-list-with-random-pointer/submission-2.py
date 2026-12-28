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
        copied = defaultdict(lambda: Node(0))
        copied[None] = None

        curr = head
        while curr:
            copied[curr].val = curr.val
            copied[curr].next = copied[curr.next]
            copied[curr].random = copied[curr.random]
            curr = curr.next
        
        return copied[head]