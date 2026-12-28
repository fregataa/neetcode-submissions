# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        self.res = head
        def rec(prev, curr):
            if curr is None:
                return 1
            nth = rec(curr, curr.next)
            orig_next = curr.next
            if n == nth:
                if prev:
                    prev.next = orig_next
                else:
                    self.res = curr.next
            return nth + 1
        rec(None, head)
        return self.res