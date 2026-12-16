# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        queue = [root]

        if root is None:
            return []

        while queue:
            level_size = len(queue)
            current_level_vals = []
            for i in range(level_size):
                current = queue.pop(0)
                if current.left:
                    queue.append(current.left)
                if current.right:
                    queue.append(current.right)
                current_level_vals.append(current.val)
            res.append(current_level_vals[-1])
        return res
                
                



        