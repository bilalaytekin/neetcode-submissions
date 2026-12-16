# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def _process(self, root, queue):
        if root:
            if root.left:
                queue.append(root.left)
            if root.right:
                queue.append(root.right)

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = deque([root])
        print(queue)

        visible = []

        while queue:
            for _ in range(len(queue)):
                node = queue.popleft()
                self._process(node, queue)
            if node:
                visible.append(node.val)
        
        return visible