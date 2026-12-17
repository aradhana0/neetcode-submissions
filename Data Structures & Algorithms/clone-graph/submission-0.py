"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        cloned = {}

        def dfs(node):
            if not node:
                return None

            if node in cloned:
                return cloned[node]

            copy = Node(node.val)
            cloned[node] = copy

            for neighbour in node.neighbors:
                copy.neighbors.append(dfs(neighbour))

            return copy

        return dfs(node)