# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        result = 0

        def search(curr, d):
            if curr is None:
                return d

            l = search(curr.left, 0)
            r = search(curr.right, 0)
            nonlocal result
            result = max(result, l+r)
            return max(l+1,r+1)
        
        search(root, 0)
        return result