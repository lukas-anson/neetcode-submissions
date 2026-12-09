# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        # do BFS and the when the len(q) == 1 that is the node we add to our answer list

        if not root:
            return []

        q = deque([root])
        answer = []
        while q:
            q_length = len(q)
            for index in range(q_length):
                current_node = q.popleft()
                if index == q_length - 1:
                    answer.append(current_node.val)
                
                if current_node.left:
                    q.append(current_node.left)
                if current_node.right:
                    q.append(current_node.right)
            
        return answer

            



        
