# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        res = ListNode()
        curr = res

        for i, l in enumerate(lists):
            if l is not None:
                heapq.heappush(heap, (l.val, i))
        
        while heap:
            _, i = heapq.heappop(heap)
            picked, pnext = lists[i], lists[i].next
            curr.next = picked
            curr = curr.next
            lists[i] = pnext
            if pnext is not None:
                heapq.heappush(heap, (pnext.val, i))
        
        return res.next