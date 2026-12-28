# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def search(curr, depth):
            if curr is None:
                return depth
            return max(
                search(curr.left, depth+1),
                search(curr.right, depth+1),
            )
        
        return search(root, 0)