"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes = {}

        curr = head
        while curr:
            nodes[curr] = Node(curr.val,None,None)
            curr = curr.next
        
        curr = head
        while curr:
            newNode = nodes[curr]
            if nodes.get(curr.next):
                newNode.next = nodes[curr.next]
            if nodes.get(curr.random):
                newNode.random = nodes[curr.random]
            curr = curr.next
        
        if head:
            return nodes[head]
        
        return None
        