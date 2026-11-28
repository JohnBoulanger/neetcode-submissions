# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxPath = float("-inf")

        def dfs(root):
            if not root: return 0

            nonlocal maxPath
            left = max(dfs(root.left), 0)
            right = max(dfs(root.right), 0)
            maxPath = max(maxPath, root.val + left + right)

            # dont include bad paths if they are below 0, can only include best path between left or right
            return root.val + max(left, right)

        dfs(root)
        return maxPath