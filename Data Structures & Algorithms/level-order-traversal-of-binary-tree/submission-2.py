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
        queue = [root]
        res = []
        current = []
        currentChildren = []

        while queue:
            nextNode = queue.pop(0)
            current.append(nextNode.val)

            leftChild = nextNode.left
            if leftChild:
                currentChildren.append(nextNode.left)
            rightChild = nextNode.right
            if rightChild:
                currentChildren.append(nextNode.right)

            if len(queue) == 0:
                res.append(current[:])
                current = []
                queue = currentChildren[:]
                currentChildren = []
        return res


        