# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        seen = defaultdict(int)
        seen[-101] = 1
        good = 0
        def dfs(root):
            nonlocal good

            if root:
                if max(
                    [
                        key for key in seen.keys()
                        if seen[key] > 0
                        ]
                        ) <= root.val:
                    good += 1
                seen[root.val] += 1
                dfs(root.left)
                dfs(root.right)
                seen[root.val] -= 1
        dfs(root)
        return good