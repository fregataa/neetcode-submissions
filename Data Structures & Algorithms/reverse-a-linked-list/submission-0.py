# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        result = None
        def rec(curr):
            if curr.next is None:
                nonlocal result
                result = curr
                return curr
            r = rec(curr.next)
            curr.next = None
            r.next = curr
            return curr
        
        if head is None:
            return None
        rec(head)
        return result
