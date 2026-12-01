"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        newGraph = {}
        q = deque()
        if node is None:
            return None
        q.append(node)
        newGraph[node] = Node(node.val)

        while q:
            oldNode = q.popleft()
            copyNode = newGraph[oldNode]
            
         

            for n in oldNode.neighbors:
                if n in newGraph:
                    newNode = newGraph[n]
                else:
                    newNode = Node(n.val)
                    newGraph[n] = newNode
                    q.append(n)
                
                copyNode.neighbors.append(newNode)

                
        

        return newGraph[node]



  