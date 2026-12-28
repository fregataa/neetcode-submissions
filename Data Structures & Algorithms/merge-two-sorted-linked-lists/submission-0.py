# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        l1 = list1
        l2 = list2
        if l1.val < l2.val:
            result = l1
            l1 = l1.next
        else:
            result = l2
            l2 = l2.next
        r = result

        while l1 and l2:
            if l1.val < l2.val:
                r.next = l1
                l1 = l1.next
            else:
                r.next = l2
                l2 = l2.next
            r = r.next

        if l1 is None:
            r.next = l2
        if l2 is None:
            r.next = l1
        return result