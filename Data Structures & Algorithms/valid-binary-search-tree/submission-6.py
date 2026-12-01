# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root, smallest, largest):
            if root is None:
                return True
            
            if not(root.val > smallest and root.val < largest):
                return False
            
            return dfs(root.left, smallest, root.val) and dfs(root.right, root.val, largest)


        
        return dfs(root, float("-infinity"), float("infinity"))
