"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return
        res = Node(node.val)
        visited = set()
        curr_map = {}

        def dfs(curr, new_curr):
            if curr in visited:
                return
            visited.add(curr)
            curr_map[curr] = new_curr
            l = []
            for n in curr.neighbors:
                if n in curr_map:
                    new_n = curr_map[n]
                else:
                    new_n = Node(n.val)
                    curr_map[n] = new_n
                dfs(n, new_n)
                l.append(new_n)
            new_curr.neighbors = l

        dfs(node, res)
        return res