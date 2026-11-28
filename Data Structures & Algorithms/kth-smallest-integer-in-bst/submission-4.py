# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        ans = None
        def dfs(root, found):
            nonlocal count, ans
            if not root or found: return

            dfs(root.left, found)
            count += 1
            # 1-indexed tree
            if count == k:
                found = True
                ans = root.val
                return
            dfs(root.right, found)
            return

        dfs(root, False)
        return ans