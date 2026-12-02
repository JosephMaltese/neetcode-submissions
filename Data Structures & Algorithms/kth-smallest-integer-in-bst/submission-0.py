# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def countNodes(node):
            if node is None:
                return 0
            return 1 + countNodes(node.left) + countNodes(node.right)
        
        def search(node, k):
            if node.left is None:
                leftCount = 0
            else:
                leftCount = countNodes(node.left)
            # If leftCount >= k, then kth smallest will be in left subtree
            if k <= leftCount:
                return search(node.left, k)
            # Current node is the kth node
            elif k == leftCount + 1:
                return node.val
            # Otherwise, must be in right sub-tree
            else:
                nodesToRemove = leftCount + 1
                return search(node.right, k - nodesToRemove)
        return search(root, k)
                

        