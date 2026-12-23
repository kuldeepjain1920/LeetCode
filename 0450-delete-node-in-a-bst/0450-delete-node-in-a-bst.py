# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:

        # Base case: Node not found
        if root is None:
            return None

        # Search in the left subtree
        if key < root.val:
            root.left = self.deleteNode(root.left, key)

        # Search in the right subtree
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)

        # Node to be deleted is found
        else:

            # Case 1: No children (leaf node)
            if root.left is None and root.right is None:
                return None

            # Case 2: Only right child
            elif root.left is None:
                return root.right

            # Case 2: Only left child
            elif root.right is None:
                return root.left

            # Case 3: Two children
            else:
                # Find inorder successor (smallest node in right subtree)
                successor = root.right

                while successor.left:
                    successor = successor.left

                # Replace current node value with successor value
                root.val = successor.val

                # Delete the inorder successor from right subtree
                root.right = self.deleteNode(root.right, successor.val)

        return root

        