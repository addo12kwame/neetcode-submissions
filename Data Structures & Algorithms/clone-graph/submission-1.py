"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        maps = {}
        def dfs(nod):
            if nod in maps:
                return maps[nod]
            root = Node(nod.val)
            maps[nod] = root
            for i in nod.neighbors:
                root.neighbors.append(dfs(i))
            return root

        x = dfs(node) if node else None
        return x

