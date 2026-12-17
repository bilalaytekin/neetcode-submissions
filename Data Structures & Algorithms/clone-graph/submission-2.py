"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = [None]*101
        
        def dfs(root):
            nonlocal visited
            
            if not root:
                return None
            if visited[root.val]:
                return visited[root.val]
                            
            node = Node(root.val)
            
            visited[root.val] = node
            
            for neighbor in root.neighbors:
                copy_neighbor = dfs(neighbor)
                node.neighbors.append(copy_neighbor)
            return node
        
        return dfs(node)    