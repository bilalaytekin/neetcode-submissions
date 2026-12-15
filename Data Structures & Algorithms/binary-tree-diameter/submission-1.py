# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        max
        if not root:
            return 0
        return max(
            self.maxDepth(root.left),
            self.maxDepth(root.right)
            ) + 1
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maximum = 0

        def maxDepth(root):
            nonlocal maximum

            if not root:
                return 0

            left = maxDepth(root.left)
            right = maxDepth(root.right)

            maximum = max(maximum, left + right)
            return max(left, right)+1

        maxDepth(root)

        return maximum