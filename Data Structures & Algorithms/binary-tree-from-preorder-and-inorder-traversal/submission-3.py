# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        inorder_index = {}
        for index, value in enumerate(inorder):
            inorder_index[value] = index

        self.preorder_index = 0

        def dfs(left, right):
            if left > right:
                return None
            
            value = preorder[self.preorder_index]
            self.preorder_index += 1
            node = TreeNode(value)
            mid = inorder_index[value]
            node.left = dfs(left, mid - 1)
            node.right = dfs(mid + 1, right)
            return node

        return dfs(0, len(preorder) - 1)
