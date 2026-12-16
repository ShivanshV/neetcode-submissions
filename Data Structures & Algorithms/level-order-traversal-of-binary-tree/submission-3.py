# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        level = 0
        if not root:
            return []
        q = deque()
        q.append((root, level))

        temp = []
        while q:
            node, l = q.popleft()
            if l == level:
                temp.append(node.val)
            else:
                res.append(temp)
                level+=1
                temp = [node.val]
            
            if node.left:
                q.append((node.left, l+1))
            if node.right:
                q.append((node.right, l+1))
        
        if temp:
            res.append(temp)
        return res
            



             