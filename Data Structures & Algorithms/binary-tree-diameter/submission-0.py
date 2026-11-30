# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
         maxTotal = 0
         def helper(root):
            nonlocal maxTotal 
            if root is None:
                return -1
            
            left = 1 + helper(root.left)
            right = 1 + helper(root.right)

            maxTotal = max(maxTotal, left+right)

            

            return max(left, right)
        
         helper(root)
         return maxTotal