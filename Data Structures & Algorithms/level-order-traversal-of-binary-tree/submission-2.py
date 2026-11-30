# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = deque()
        if root is None:
            return []
        q.append((root,0))
        level = 0
        temp = []
        while q:
            
            node, Nodelevel = q[0]
            if Nodelevel == level:
                temp.append(q.popleft()[0].val)
                if node.left:
                    q.append((node.left, Nodelevel+1))
                
                if node.right:
                    q.append((node.right, Nodelevel+1))
            else:
                level+=1
                res.append(temp)
                temp = []
        if temp:
            res.append(temp)
        
        return res




