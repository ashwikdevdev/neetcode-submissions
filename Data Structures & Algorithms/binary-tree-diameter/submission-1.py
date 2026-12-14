# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# def maxDepth(self, root: Optional[TreeNode]) -> int:
#     if not root:
#         return 0
    
#     left = self.maxDepth(root.left)
#     right = self.maxDepth(root.right)

#     return 1 + max(left, right)

class Solution:
    
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
       
        maxdia = 0
        def height (node: Optional[TreeNode]) -> int:
            nonlocal maxdia
            if node is None:
                return 0

            left_height = height(node.left)
            right_height = height(node.right)

            maxdia = max(maxdia, left_height + right_height)
            return 1 + (max(left_height,right_height))
        height(root)
        return maxdia



        