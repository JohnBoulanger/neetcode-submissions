# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        idx = {val: i for i, val in enumerate(inorder)}
        p = 0

        def build(l, r):
            nonlocal p
            if l > r:
                return None

            root = TreeNode(preorder[p])
            p += 1
            
            i = idx[root.val]
            root.left = build(l, i-1)
            root.right = build(i+1, r)
            return root

        return build(0, len(preorder) -1)