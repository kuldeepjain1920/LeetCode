# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def validate(node, min_val, max_val):

            # An empty subtree is a valid BST
            if node is None:
                return True

            # Check whether the current node violates BST constraints
            if node.val <= min_val or node.val >= max_val:
                return False

            # Validate left and right subtrees with updated ranges
            return (
                validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val)
            )

        return validate(root, float('-inf'), float('inf'))