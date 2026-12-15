# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        # dfs down the tree
        # store a global variable assigned to k
        # need to figure out how to decrement the global variable after getting to the bottom of the tree and when we reaach that var = 0 we return the value 
        
        self.value = k
        self.answer = 0

        def dfs(node):
            if not node:
                return 0

            dfs(node.left)
            self.value -= 1
            if self.value == 0:
                self.answer = node.val
            dfs(node.right)
            return self.answer
        return dfs(root)