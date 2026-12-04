# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        while current is not None:
            if current.val == p.val or current.val == q.val or (p.val < current.val and current.val < q.val) or (q.val < current.val and current.val < p.val):
                return current
            if p.val < current.val and q.val < current.val:
                current = current.left
            else:
                current = current.right
        