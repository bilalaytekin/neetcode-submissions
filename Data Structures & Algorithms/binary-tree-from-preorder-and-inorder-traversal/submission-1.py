# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        where = {inorder[i]:i for i in range(len(inorder))}
        preorder_index = 0

        def process(left, right):
            nonlocal preorder_index

            if preorder_index == len(preorder) or left == right:
                return None

            root = TreeNode(preorder[preorder_index])
            preorder_index += 1
            root.left = process(left, where[root.val])
            root.right = process(where[root.val]+1, right)

            return root

        return process(0, len(preorder))