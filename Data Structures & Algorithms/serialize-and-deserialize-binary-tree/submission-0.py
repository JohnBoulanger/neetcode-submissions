# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        tree = ""

        # build tree using preorder traversal
        def dfs(root):
            nonlocal tree
            if not root: 
                tree += "None%"
                return

            tree += f"{str(root.val)}%"
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        return tree[:-1]
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        treeStr = data.split("%")
        tree = []
        for strNode in treeStr:
            if strNode == "None":
                tree.append(None)
            else:
                tree.append(int(strNode))

        # tree holds structure of binary tree in preorder format, construct it
        def build():
            nonlocal i
            val = tree[i]
            i += 1
            if val is None:
                return None

            # build tree in preorder since thats what tree[] holds
            node = TreeNode(val)
            node.left = build() 
            node.right = build()
            return node       


        i = 0
        return build()