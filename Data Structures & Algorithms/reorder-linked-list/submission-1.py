# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        
        orig = []
        rev = []
        curr = head

        while curr:
            orig.append(curr)
            curr = curr.next
        if len(orig) == 1:
            return
        rev = orig[::-1]
        for idx in range(len(orig)//2):
            orig[idx].next = rev[idx]
            rev[idx].next = orig[idx+1]
        else:
            orig[idx+1].next = None