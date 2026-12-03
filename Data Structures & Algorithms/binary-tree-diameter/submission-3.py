# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def heightOfTree(root):
            if not root:
                return 0
                
            return max(heightOfTree(root.left) , heightOfTree(root.right)) + 1

        diameter = 0

        def calcDiameter(root):
            nonlocal diameter
            if not root:
                return 0

            diameter = max(diameter, (heightOfTree(root.left) + heightOfTree(root.right) ))

            if root.left:
                calcDiameter(root.left)

            if root.right:
                calcDiameter(root.right)

            return diameter

        return calcDiameter(root)