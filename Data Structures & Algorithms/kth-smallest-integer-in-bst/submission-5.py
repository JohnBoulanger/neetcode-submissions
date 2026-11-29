# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        cur = root
        count = 0

        while stack or cur:
            # dfs on left
            while cur:
                stack.append(cur)
                cur = cur.left

            # parent
            cur = stack.pop()
            count += 1
            if count == k:
                return cur.val
            
            # dfs on right
            cur = cur.right

        return -1