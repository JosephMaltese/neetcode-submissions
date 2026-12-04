# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def search(node):
            if node is None:
                return 0
            if node.val == p.val or node.val == q.val:
                return 1 + search(node.left) + search(node.right)
            return search(node.left) + search(node.right)
        
        current = root

        while current is not None:
            if current.val == p.val or current.val == q.val:
                return current
            searchLeft = search(current.left)
            # print(searchLeft)
            if searchLeft == 1:
                return current
            elif searchLeft == 2:
                current = current.left
            else:
                current = current.right
        return current