# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:


        if p.val < q.val:
            low = p
            high = q
        else:
            low = q
            high = p
        
        def helper(root, low, high):
            if root.val >= low.val and root.val <= high.val:
                return root
            elif low.val < root.val and high.val < root.val:
                return helper(root.left, low, high)
            elif low.val > root.val and high.val > root.val:
                return helper(root.right, low, high)
        
            
        

        return helper(root, low, high)


