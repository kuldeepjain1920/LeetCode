# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def checkHeight(node):

            # Base case: Empty tree has height 0
            if node is None:
                return 0

            # Calculate left subtree height
            left_height = checkHeight(node.left)

            # If left subtree is unbalanced, return -1
            if left_height == -1:
                return -1

            # Calculate right subtree height
            right_height = checkHeight(node.right)

            # If right subtree is unbalanced, return -1
            if right_height == -1:
                return -1

            # Check balance factor
            if abs(left_height - right_height) > 1:
                return -1

            # Return current node height
            return 1 + max(left_height, right_height)

        # Tree is balanced if height is not -1
        return checkHeight(root) != -1
        