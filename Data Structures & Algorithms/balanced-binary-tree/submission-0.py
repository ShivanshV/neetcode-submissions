# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def helper(root):
            if root is None:
                return (True, 0)
            
            left = helper(root.left)
            right = helper(root.right)

            print(f"{root.val} : {left} , {right}")

            return (left[0] and right[0] and abs(left[1]-right[1]) <= 1, 1+max(left[1],right[1]))
        
        res = helper(root)[0]
        return res
        

            