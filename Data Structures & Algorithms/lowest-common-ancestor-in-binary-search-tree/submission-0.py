# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        seen = set()
        root.parent = None
        def dfs(root):
            if root is None:
                return
            if root.left:
                root.left.parent = root
            if root.right:
                root.right.parent = root
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        pAncestors = set()
        while p:
            pAncestors.add(p.val)
            p = p.parent
        while q and q.val not in pAncestors:
            q = q.parent
        return q