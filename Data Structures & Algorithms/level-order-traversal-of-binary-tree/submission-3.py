# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        res = []
        queue = [root]

        while queue:
            qLen = len(queue)
            level = []
            for i in range(qLen):
                current = queue.pop(0)
                level.append(current.val)
                left = current.left
                if left:
                    queue.append(left)
                right = current.right
                if right:
                    queue.append(right)
            res.append(level)
        return res


        