# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        s = ""
        def dfs(root):
            nonlocal s
            if not root:
                s += "None%"
                return
            
            s += str(root.val) + "%"
            dfs(root.left)
            dfs(root.right)

            return
        
        dfs(root)
        return s[:-1]

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        treeStr = data.split("%")
        tree = []
        for val in treeStr:
            if val == "None":
                tree.append(None)
            else:
                tree.append(int(val))

        p = 0
        def build():
            nonlocal p
            if tree[p] is None:
                p += 1
                return None
            
            root = TreeNode(tree[p])
            p += 1
            root.left = build()
            root.right = build()

            return root

        return build()
        