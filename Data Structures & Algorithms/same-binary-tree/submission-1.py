# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right

# class Solution:
#     def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
#         equal = True
#         out=[]
#         if not p:
#             if not q:
#                 print("both empty")
#                 return True

#             else:
#                 ("hooligang")
#                 return False
        
#         def stackout( p: Optional[TreeNode]) -> None:
#             if not p:
#                 out.append('null')
#                 return
#             out.append(p.val)
#             stackout(p.left)
#             stackout(p.right)
#             return 

#         stackout(p)
#         pout = out
#         out = []
#         stackout(q)
#         qout = out
#         return pout == qout
        

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Both are empty
        if not p and not q:
            return True
        # One is empty, or values don't match
        if not p or not q or p.val != q.val:
            return False
        # Recursively check left and right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)        