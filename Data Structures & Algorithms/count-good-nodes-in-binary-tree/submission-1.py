# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def helper(node, largestVal):
            nonlocal res
            if node is None:
                return
            
            if node.val >= largestVal:
                res+=1
                largestVal = node.val
                
            
            helper(node.left, largestVal)
            helper(node.right,largestVal)
        
        helper(root, float("-infinity"))

        return res