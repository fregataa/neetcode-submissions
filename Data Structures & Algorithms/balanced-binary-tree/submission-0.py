# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def search(curr, d):
            if curr is None:
                return d, True
            
            ln, lr = search(curr.left, d+1)
            rn, rr = search(curr.right, d+1)
            if not lr or not rr:
                return 0, False
            if abs(ln-rn) > 1:
                return 0, False
            return max(ln, rn), True
        
        _, result = search(root, 0)
        return result