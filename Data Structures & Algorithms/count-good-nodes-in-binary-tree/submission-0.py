# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def dfs(currentNode, currentMax: int):
            nonlocal res
            if currentNode is None:
                return
            if currentNode.val >= currentMax:
                res+=1
                currentMax = currentNode.val
            dfs(currentNode.left, currentMax)
            dfs(currentNode.right, currentMax)
        dfs(root, -101)
        return res
        