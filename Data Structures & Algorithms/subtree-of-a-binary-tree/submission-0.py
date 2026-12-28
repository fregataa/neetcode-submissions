# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None:
            return True

        def check(curr, sub):
            if curr is None and sub is None:
                return True
            if curr is None or sub is None:
                return False
            if curr.val != sub.val:
                return False
            return check(curr.left, sub.left) and check(curr.right, sub.right)
        
        q = deque([root])
        while q:
            curr = q.popleft()
            if curr is None:
                continue
            if curr.val == subRoot.val:
                if check(curr, subRoot):
                    return True
            q.append(curr.left)
            q.append(curr.right)
        return False