# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        # The longest path found so far, measured in edges (the lines between nodes).
        # It's stored on self so every dfs call can update the same value.
        self.res = 0

        # dfs returns the HEIGHT of the subtree at curr: how many nodes are on
        # the longest path from curr straight down to a leaf.
        # While doing that, it also checks whether the longest path that bends
        # at curr is the best one seen so far.
        def dfs(curr):
            # An empty spot has height 0.
            if not curr:
                return 0

            # The longest path that bends at curr goes down the left side, through curr,
            # and down the right side. Its length in edges is left height + right height.
            self.res = max(self.res, dfs(curr.left) + dfs(curr.right))

            # Tell the parent how tall this subtree is: curr itself plus its taller side.
            return 1 + max(dfs(curr.left), dfs(curr.right))

        dfs(root)
        return self.res