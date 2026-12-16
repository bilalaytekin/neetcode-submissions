# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(root, lowest, highest):
            if not root:
                return True
            if not(lowest < root.val < highest):
                return False
            return dfs(root.left, lowest, root.val) and dfs(root.right, root.val, highest)

        MIN = -1000000000-1
        MAX =  1000000000+1
        return dfs(root, MIN, MAX)