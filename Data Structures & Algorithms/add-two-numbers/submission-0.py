# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        self.res = None
        self.prev = None
        self.over_ten = False

        def add(p1, p2):
            added = 0
            if p1 is not None:
                added += p1.val
                p1 = p1.next
            if p2 is not None:
                added += p2.val
                p2 = p2.next
            if self.over_ten:
                added += 1
            val = added % 10
            if added >= 10:
                self.over_ten = True
            else:
                self.over_ten = False
            new = ListNode(val)
             
            if self.res is None:
                self.res = new
            if self.prev is None:
                self.prev = new
            else:
                self.prev.next = new
                self.prev = self.prev.next
            return p1, p2
        
        while l1 or l2:
            l1, l2 = add(l1, l2)

        if self.over_ten:
            self.prev.next = ListNode(1)
        
        return self.res
