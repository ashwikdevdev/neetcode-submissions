# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# class Solution:
#     maxdepth = 0
#     depth = 1
#     def maxDepth(self, root: Optional[TreeNode]) -> int:
#         if root is None:
#             self.depth -= 1
#             return self.maxdepth
#         self.maxdepth = max(self.maxdepth,self.depth)
#         self.depth += 1
#         self.maxDepth(root.left)
#         self.depth += 1
#         self.maxDepth(root.right)
#         self.depth -= 1
#         return self.maxdepth


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return 1 + max(left, right)
        