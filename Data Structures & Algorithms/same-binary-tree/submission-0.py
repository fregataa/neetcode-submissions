# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pl, ql = [p], [q]
        while pl:
            pnext, qnext = [], []
            for pn, qn in zip(pl, ql):
                if pn is None and qn is None:
                    continue
                if pn is None or qn is None:
                    return False
                if pn.val != qn.val:
                    return False
                pnext.append(pn.left)
                pnext.append(pn.right)
                qnext.append(qn.left)
                qnext.append(qn.right)
            pl = pnext[:]
            ql = qnext[:]

        if ql:
            return False
        return True
