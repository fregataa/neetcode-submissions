# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev_tail = dummy      # 직전 그룹의 마지막 노드
        curr = head

        while True:
            group = []
            while curr and len(group) < k:
                group.append(curr)
                curr = curr.next

            if len(group) < k:         # 모자라면 그대로 두고 종료
                return dummy.next

            for i in range(1, k):      # 그룹 내부 뒤집기
                group[i].next = group[i-1]

            group[0].next = curr       # 뒤집힌 그룹의 끝 -> 다음 그룹의 시작
            prev_tail.next = group[-1] # 직전 그룹 -> 뒤집힌 그룹의 머리
            prev_tail = group[0]