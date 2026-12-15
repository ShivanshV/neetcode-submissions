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
            high = p
            low = q

        def helper(root, low, high):
            if low.val <= root.val <= high.val:
                return root
            
            if root.val > high.val:
                return helper(root.left, low, high)
            elif root.val < low.val:
                return helper(root.right, low, high)
            
            return None
        
        return helper(root, low, high)




