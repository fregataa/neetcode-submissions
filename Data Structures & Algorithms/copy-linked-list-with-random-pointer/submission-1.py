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
        if head is None:
            return
        curr = head
        l = []
        idx = 0
        node_idx = {}

        while curr:
            l.append(curr)
            node_idx[curr] = idx
            curr = curr.next
            idx += 1

        new_l = []
        for i, node in enumerate(l):
            new = Node(node.val)
            new_l.append(new)
            if i > 0:
                new_l[i-1].next = new

        for i, node in enumerate(l):
            if node.random in node_idx:
                rand_idx = node_idx[node.random]
                new_l[i].random = new_l[rand_idx]
        return new_l[0]